"""Run the config-driven NTUA backup baseline experiment."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import yaml


PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.data_loading.load_ntua import create_subject_wise_split, load_ntua_manifest  # noqa: E402
from src.evaluation.evaluate_classification import (  # noqa: E402
    aggregate_image_predictions_to_subject,
    choose_best_threshold,
    compute_binary_classification_metrics,
    compute_threshold_metrics,
)
from src.features.image_features import extract_basic_image_features, feature_names  # noqa: E402
from src.models.image_baselines import fit_predict_model, make_image_feature_baselines  # noqa: E402
from src.preprocessing.image_preprocess import preprocess_image  # noqa: E402
from src.uncertainty.calibration import (  # noqa: E402
    brier_score,
    calibration_bins,
    confidence_summary,
    expected_calibration_error,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--config",
        default=str(PROJECT_ROOT / "experiments" / "configs" / "ntua_backup_baseline.yaml"),
        help="Path to the NTUA backup baseline YAML config.",
    )
    return parser.parse_args()


def _project_path(path_value: str | Path) -> Path:
    path = Path(path_value)
    if path.is_absolute():
        return path
    return PROJECT_ROOT / path


def _load_config(config_path: Path) -> dict:
    if not config_path.exists():
        raise FileNotFoundError(f"Config file not found: {config_path}")
    with config_path.open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def _filter_modality(manifest: pd.DataFrame, modality_filter: str) -> pd.DataFrame:
    requested = modality_filter.strip().lower()
    if requested in {"dat", "dat scan", "datscan"}:
        mask = (
            manifest["modality"].astype(str).str.lower().eq("dat")
            | manifest["image_type"].astype(str).str.lower().str.contains("dat", na=False)
        )
    else:
        mask = manifest["modality"].astype(str).str.lower().eq(requested)
    filtered = manifest.loc[mask].copy()
    if filtered.empty:
        raise ValueError(f"No images found for modality filter: {modality_filter}")
    return filtered.reset_index(drop=True)


def _extract_feature_table(
    manifest_split: pd.DataFrame,
    split_name: str,
    image_size: tuple[int, int],
    label_column: str,
) -> pd.DataFrame:
    rows = []
    for record in manifest_split.itertuples(index=False):
        image_path = _project_path(record.image_path)
        if not image_path.exists():
            raise FileNotFoundError(f"Image listed in manifest does not exist: {image_path}")
        image = preprocess_image(image_path, size=image_size)
        features = extract_basic_image_features(image)
        features.update(
            {
                "subject_id": record.subject_id,
                "diagnosis": record.diagnosis,
                label_column: int(getattr(record, label_column)),
                "split_group_id": record.split_group_id,
                "image_path": record.image_path,
                "file_name": record.file_name,
                "split": split_name,
            }
        )
        rows.append(features)
    if not rows:
        raise ValueError(f"No feature rows extracted for split: {split_name}")
    return pd.DataFrame(rows)


def _threshold_values(evaluation_config: dict) -> np.ndarray:
    start = float(evaluation_config["threshold_grid_start"])
    end = float(evaluation_config["threshold_grid_end"])
    step = float(evaluation_config["threshold_grid_step"])
    if step <= 0:
        raise ValueError("threshold_grid_step must be positive.")
    values = np.arange(start, end + (step / 2.0), step)
    return np.round(values, 10)


def _prediction_frame_for_split(
    feature_split: pd.DataFrame,
    model_name: str,
    probabilities: np.ndarray,
    label_column: str,
    selected_threshold: float | None = None,
) -> pd.DataFrame:
    output = feature_split[
        ["subject_id", "diagnosis", label_column, "image_path", "file_name", "split"]
    ].copy()
    output = output.rename(columns={label_column: "y_true"})
    output["model_name"] = model_name
    output["y_prob"] = probabilities
    output["y_pred_default"] = (output["y_prob"] >= 0.5).astype(int)
    output["selected_threshold"] = selected_threshold
    if selected_threshold is None:
        output["y_pred_selected"] = output["y_pred_default"]
    else:
        output["y_pred_selected"] = (output["y_prob"] >= selected_threshold).astype(int)
    output["y_pred"] = output["y_pred_default"]
    return output


def _subject_predictions(image_predictions: pd.DataFrame, threshold: float | None = None) -> pd.DataFrame:
    base = image_predictions[["model_name", "subject_id", "y_true", "y_prob", "y_pred"]].copy()
    aggregated = aggregate_image_predictions_to_subject(base)
    if threshold is not None:
        aggregated["selected_threshold"] = threshold
        aggregated["y_pred_selected"] = (aggregated["y_prob"] >= threshold).astype(int)
    else:
        aggregated["selected_threshold"] = None
        aggregated["y_pred_selected"] = aggregated["y_pred_default"]
    return aggregated


def _metric_row(
    model_name: str,
    level: str,
    threshold: float,
    y_true,
    y_prob,
    n_subjects: int,
    n_images: int,
    notes: str,
) -> dict:
    y_pred = (np.asarray(y_prob, dtype=float) >= threshold).astype(int)
    metrics = compute_binary_classification_metrics(y_true, y_pred, y_prob)
    return {
        "model_name": model_name,
        "level": level,
        "threshold": float(threshold),
        "accuracy": metrics["accuracy"],
        "balanced_accuracy": metrics["balanced_accuracy"],
        "sensitivity": metrics["sensitivity"],
        "specificity": metrics["specificity"],
        "precision": metrics["precision"],
        "recall": metrics["recall"],
        "f1": metrics["f1"],
        "roc_auc": metrics["roc_auc"],
        "brier_score": brier_score(y_true, y_prob),
        "expected_calibration_error": expected_calibration_error(y_true, y_prob),
        "n_subjects": int(n_subjects),
        "n_images": int(n_images),
        "notes": notes,
    }


def _calibration_report_entry(y_true, y_prob) -> dict:
    return {
        "brier_score": brier_score(y_true, y_prob),
        "expected_calibration_error": expected_calibration_error(y_true, y_prob),
        "confidence_summary": confidence_summary(y_prob),
        "calibration_bins": calibration_bins(y_true, y_prob),
    }


def _assert_split_disjoint(*splits: pd.DataFrame) -> None:
    seen: dict[str, str] = {}
    names = ["train", "val", "test"]
    for name, split in zip(names, splits):
        for subject_id in split["subject_id"].astype(str).unique():
            if subject_id in seen:
                raise ValueError(f"Subject leakage detected: {subject_id} in {seen[subject_id]} and {name}")
            seen[subject_id] = name


def main() -> None:
    args = parse_args()
    config = _load_config(_project_path(args.config))

    dataset_config = config["dataset"]
    split_config = config["splits"]
    preprocessing_config = config["preprocessing"]
    evaluation_config = config["evaluation"]
    outputs = {key: _project_path(value) for key, value in config["outputs"].items()}
    for output_path in outputs.values():
        output_path.parent.mkdir(parents=True, exist_ok=True)

    manifest = load_ntua_manifest(_project_path(dataset_config["manifest_path"]))
    dat_manifest = _filter_modality(manifest, dataset_config["modality_filter"])
    train_manifest, val_manifest, test_manifest = create_subject_wise_split(
        dat_manifest,
        test_size=float(split_config["test_size"]),
        val_size=float(split_config["val_size"]),
        random_state=int(split_config["random_state"]),
    )
    _assert_split_disjoint(train_manifest, val_manifest, test_manifest)

    image_size = tuple(int(value) for value in preprocessing_config["image_size"])
    label_column = dataset_config["label_column"]
    train_features = _extract_feature_table(train_manifest, "train", image_size, label_column)
    val_features = _extract_feature_table(val_manifest, "val", image_size, label_column)
    test_features = _extract_feature_table(test_manifest, "test", image_size, label_column)
    feature_table = pd.concat([train_features, val_features, test_features], ignore_index=True)
    feature_table.to_csv(outputs["feature_table"], index=False)

    feature_columns = feature_names()
    model_config = config["models"]
    baselines = make_image_feature_baselines(
        random_state=int(split_config["random_state"]),
        model_config=model_config,
    )
    enabled_models = {
        name: model
        for name, model in baselines.items()
        if model_config.get(name, {}).get("enabled", True)
    }
    if not enabled_models:
        raise ValueError("No enabled models configured.")

    threshold_grid = _threshold_values(evaluation_config)
    optimize_for = evaluation_config.get("optimize_threshold_for", "balanced_accuracy")

    all_image_predictions = []
    all_subject_predictions = []
    threshold_rows = []
    comparison_rows = []
    calibration_report: dict[str, object] = {}
    selected_thresholds: dict[str, float] = {}

    for model_name, model in enabled_models.items():
        fitted_model, train_predictions = fit_predict_model(
            model, model_name, train_features, train_features, feature_columns, label_column
        )
        val_prob = fitted_model.predict_proba(val_features[feature_columns])[:, 1]
        test_prob = fitted_model.predict_proba(test_features[feature_columns])[:, 1]

        val_predictions = _prediction_frame_for_split(
            val_features, model_name, val_prob, label_column
        )
        test_predictions = _prediction_frame_for_split(
            test_features, model_name, test_prob, label_column
        )

        val_subject_default = _subject_predictions(val_predictions)
        image_threshold_table = compute_threshold_metrics(
            val_predictions["y_true"], val_predictions["y_prob"], threshold_grid
        )
        image_threshold_table.insert(0, "level", "image")
        image_threshold_table.insert(0, "model_name", model_name)

        subject_threshold_table = compute_threshold_metrics(
            val_subject_default["y_true"], val_subject_default["y_prob"], threshold_grid
        )
        subject_threshold_table.insert(0, "level", "subject")
        subject_threshold_table.insert(0, "model_name", model_name)

        threshold_rows.extend(image_threshold_table.to_dict(orient="records"))
        threshold_rows.extend(subject_threshold_table.to_dict(orient="records"))

        selected_threshold, selected_row = choose_best_threshold(subject_threshold_table, optimize_for)
        selected_thresholds[model_name] = selected_threshold

        val_predictions["selected_threshold"] = selected_threshold
        val_predictions["y_pred_selected"] = (val_predictions["y_prob"] >= selected_threshold).astype(int)
        test_predictions["selected_threshold"] = selected_threshold
        test_predictions["y_pred_selected"] = (test_predictions["y_prob"] >= selected_threshold).astype(int)
        test_subject_default = _subject_predictions(test_predictions)
        test_subject_selected = _subject_predictions(test_predictions, threshold=selected_threshold)

        all_image_predictions.append(val_predictions)
        all_image_predictions.append(test_predictions)
        subject_output = test_subject_default.copy()
        subject_output["split"] = "test"
        subject_output["y_pred_selected"] = test_subject_selected["y_pred_selected"]
        all_subject_predictions.append(subject_output)

        comparison_rows.append(
            _metric_row(
                model_name,
                "image_default",
                0.5,
                test_predictions["y_true"],
                test_predictions["y_prob"],
                test_predictions["subject_id"].nunique(),
                len(test_predictions),
                "Test image-level metrics at default threshold 0.5.",
            )
        )
        comparison_rows.append(
            _metric_row(
                model_name,
                "subject_default",
                0.5,
                test_subject_default["y_true"],
                test_subject_default["y_prob"],
                test_subject_default["subject_id"].nunique(),
                int(test_subject_default["image_count"].sum()),
                "Test subject-level mean-probability metrics at threshold 0.5.",
            )
        )
        comparison_rows.append(
            _metric_row(
                model_name,
                "subject_validation_selected",
                selected_threshold,
                test_subject_selected["y_true"],
                test_subject_selected["y_prob"],
                test_subject_selected["subject_id"].nunique(),
                int(test_subject_selected["image_count"].sum()),
                f"Threshold selected on validation subject-level {optimize_for}.",
            )
        )

        calibration_report[model_name] = {
            "selected_threshold": selected_threshold,
            "selection_source": "validation subject-level threshold analysis",
            "selection_metric": optimize_for,
            "validation_selected_row": selected_row,
            "test_image_default": _calibration_report_entry(
                test_predictions["y_true"], test_predictions["y_prob"]
            ),
            "test_subject_default": _calibration_report_entry(
                test_subject_default["y_true"], test_subject_default["y_prob"]
            ),
        }
        all_image_predictions.append(
            train_predictions[
                ["subject_id", "diagnosis", label_column, "image_path", "file_name", "split"]
            ]
            .rename(columns={label_column: "y_true"})
            .assign(
                model_name=model_name,
                y_prob=fitted_model.predict_proba(train_features[feature_columns])[:, 1],
            )
        )

    image_predictions = pd.concat(all_image_predictions, ignore_index=True)
    if "y_pred_default" not in image_predictions.columns:
        image_predictions["y_pred_default"] = (image_predictions["y_prob"] >= 0.5).astype(int)
    image_predictions["y_pred_default"] = image_predictions["y_pred_default"].fillna(
        (image_predictions["y_prob"] >= 0.5).astype(int)
    )
    image_predictions.to_csv(outputs["image_predictions"], index=False)

    subject_predictions = pd.concat(all_subject_predictions, ignore_index=True)
    subject_predictions.to_csv(outputs["subject_predictions"], index=False)

    threshold_analysis = pd.DataFrame(threshold_rows)
    threshold_analysis.to_csv(outputs["threshold_analysis_csv"], index=False)

    comparison = pd.DataFrame(comparison_rows)
    comparison.to_csv(outputs["model_comparison_csv"], index=False)

    metrics = {
        "dataset": dataset_config["name"],
        "warning": (
            "NTUA is a backup development dataset only. Metrics are pipeline reliability "
            "checks, not clinical validation or final publication evidence."
        ),
        "split": {
            "split_by_subject": bool(split_config["split_by_subject"]),
            "test_size": float(split_config["test_size"]),
            "val_size": float(split_config["val_size"]),
            "random_state": int(split_config["random_state"]),
            "train_subjects": int(train_manifest["subject_id"].nunique()),
            "val_subjects": int(val_manifest["subject_id"].nunique()),
            "test_subjects": int(test_manifest["subject_id"].nunique()),
            "train_images": int(len(train_manifest)),
            "val_images": int(len(val_manifest)),
            "test_images": int(len(test_manifest)),
        },
        "selected_thresholds": selected_thresholds,
        "model_comparison": comparison_rows,
        "threshold_selection_rule": "validation subject-level only",
        "test_set_used_for_threshold_selection": False,
    }

    outputs["metrics_json"].write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    outputs["calibration_json"].write_text(json.dumps(calibration_report, indent=2), encoding="utf-8")

    print(f"feature_table={outputs['feature_table']}")
    print(f"image_predictions={outputs['image_predictions']}")
    print(f"subject_predictions={outputs['subject_predictions']}")
    print(f"model_comparison={outputs['model_comparison_csv']}")
    print(f"threshold_analysis={outputs['threshold_analysis_csv']}")
    print(f"calibration_report={outputs['calibration_json']}")
    print(f"metrics_json={outputs['metrics_json']}")
    print(json.dumps(metrics["selected_thresholds"], indent=2))


if __name__ == "__main__":
    main()
