"""Run leakage-aware NTUA baselines on handcrafted DaT image features."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.data_loading.load_ntua import create_subject_wise_split, load_ntua_manifest  # noqa: E402
from src.evaluation.evaluate_classification import binary_classification_metrics  # noqa: E402
from src.features.image_features import extract_basic_image_features, feature_names  # noqa: E402
from src.models.image_baselines import make_image_feature_baselines  # noqa: E402
from src.preprocessing.image_preprocess import preprocess_image  # noqa: E402
from src.uncertainty.calibration import (  # noqa: E402
    brier_score,
    confidence_distribution,
    expected_calibration_error,
    reliability_bins,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--manifest",
        default=str(PROJECT_ROOT / "data" / "processed" / "ntua_manifest.csv"),
        help="Generated NTUA manifest CSV.",
    )
    parser.add_argument("--test-size", type=float, default=0.2)
    parser.add_argument("--val-size", type=float, default=0.2)
    parser.add_argument("--random-state", type=int, default=42)
    return parser.parse_args()


def _resolve_image_path(path_value: str) -> Path:
    path = Path(path_value)
    if path.is_absolute():
        return path
    return PROJECT_ROOT / path


def _extract_feature_table(df: pd.DataFrame, split_name: str) -> pd.DataFrame:
    rows = []
    dat_df = df.loc[df["modality"] == "DAT"].copy()
    if dat_df.empty:
        raise ValueError(f"No DaT images found in {split_name} split.")

    for record in dat_df.itertuples(index=False):
        image_path = _resolve_image_path(record.image_path)
        if not image_path.exists():
            raise FileNotFoundError(f"Image listed in manifest does not exist: {image_path}")
        image = preprocess_image(image_path)
        features = extract_basic_image_features(image)
        features.update(
            {
                "subject_id": record.subject_id,
                "diagnosis": record.diagnosis,
                "diagnosis_binary": int(record.diagnosis_binary),
                "image_path": record.image_path,
                "file_name": record.file_name,
                "split": split_name,
            }
        )
        rows.append(features)
    return pd.DataFrame(rows)


def _subject_level_predictions(predictions: pd.DataFrame, model_name: str) -> pd.DataFrame:
    prob_col = f"{model_name}_probability_pd"
    pred_col = f"{model_name}_prediction"
    grouped = (
        predictions.groupby(["subject_id", "diagnosis_binary"], as_index=False)
        .agg(probability_pd=(prob_col, "mean"))
    )
    grouped[pred_col] = (grouped["probability_pd"] >= 0.5).astype(int)
    grouped = grouped.rename(columns={"probability_pd": prob_col})
    return grouped


def main() -> None:
    args = parse_args()
    manifest_path = Path(args.manifest)
    if not manifest_path.is_absolute():
        manifest_path = PROJECT_ROOT / manifest_path

    results_dir = PROJECT_ROOT / "experiments" / "results"
    results_dir.mkdir(parents=True, exist_ok=True)

    manifest = load_ntua_manifest(manifest_path)
    train_df, val_df, test_df = create_subject_wise_split(
        manifest,
        test_size=args.test_size,
        val_size=args.val_size,
        random_state=args.random_state,
    )

    train_features = _extract_feature_table(train_df, "train")
    val_features = _extract_feature_table(val_df, "val")
    test_features = _extract_feature_table(test_df, "test")
    feature_table = pd.concat([train_features, val_features, test_features], ignore_index=True)

    names = feature_names()
    X_train = train_features[names]
    y_train = train_features["diagnosis_binary"].astype(int)
    X_test = test_features[names]
    y_test = test_features["diagnosis_binary"].astype(int)

    if y_train.nunique() < 2 or y_test.nunique() < 2:
        raise ValueError("Train and test splits must both contain PD and Non-PD subjects.")

    predictions = test_features[
        ["subject_id", "diagnosis", "diagnosis_binary", "image_path", "file_name", "split"]
    ].copy()
    metrics: dict[str, object] = {
        "dataset": "NTUA Parkinson Dataset",
        "warning": (
            "Backup development dataset only. These are not PPMI results and are not "
            "publication-grade clinical claims."
        ),
        "split": {
            "test_size": args.test_size,
            "val_size": args.val_size,
            "random_state": args.random_state,
            "train_subjects": int(train_df["subject_id"].nunique()),
            "val_subjects": int(val_df["subject_id"].nunique()),
            "test_subjects": int(test_df["subject_id"].nunique()),
            "train_dat_subjects": int(train_features["subject_id"].nunique()),
            "val_dat_subjects": int(val_features["subject_id"].nunique()),
            "test_dat_subjects": int(test_features["subject_id"].nunique()),
            "train_dat_images": int(len(train_features)),
            "val_dat_images": int(len(val_features)),
            "test_dat_images": int(len(test_features)),
        },
        "models": {},
    }

    for model_name, model in make_image_feature_baselines(random_state=args.random_state).items():
        model.fit(X_train, y_train)
        image_pred = model.predict(X_test)
        image_prob = model.predict_proba(X_test)[:, 1]

        predictions[f"{model_name}_prediction"] = image_pred
        predictions[f"{model_name}_probability_pd"] = image_prob

        image_metrics = binary_classification_metrics(y_test, image_pred, image_prob)
        image_metrics["brier_score"] = brier_score(y_test, image_prob)
        image_metrics["expected_calibration_error"] = expected_calibration_error(y_test, image_prob)
        image_metrics["confidence_distribution"] = confidence_distribution(image_prob)
        image_metrics["reliability_bins"] = reliability_bins(y_test, image_prob)

        subject_predictions = _subject_level_predictions(predictions, model_name)
        subject_metrics = binary_classification_metrics(
            subject_predictions["diagnosis_binary"],
            subject_predictions[f"{model_name}_prediction"],
            subject_predictions[f"{model_name}_probability_pd"],
        )
        subject_metrics["brier_score"] = brier_score(
            subject_predictions["diagnosis_binary"],
            subject_predictions[f"{model_name}_probability_pd"],
        )
        subject_metrics["expected_calibration_error"] = expected_calibration_error(
            subject_predictions["diagnosis_binary"],
            subject_predictions[f"{model_name}_probability_pd"],
        )

        metrics["models"][model_name] = {
            "image_level": image_metrics,
            "subject_level_mean_probability": subject_metrics,
        }

    feature_table_path = results_dir / "ntua_feature_table.csv"
    predictions_path = results_dir / "ntua_baseline_predictions.csv"
    metrics_path = results_dir / "ntua_baseline_metrics.json"

    feature_table.to_csv(feature_table_path, index=False)
    predictions.to_csv(predictions_path, index=False)
    metrics_path.write_text(json.dumps(metrics, indent=2), encoding="utf-8")

    print(f"feature_table={feature_table_path}")
    print(f"predictions={predictions_path}")
    print(f"metrics={metrics_path}")
    print(json.dumps(metrics["split"], indent=2))


if __name__ == "__main__":
    main()
