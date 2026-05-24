"""Classification evaluation helpers for binary screening experiments."""

from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)


def compute_binary_classification_metrics(y_true, y_pred, y_prob=None) -> dict[str, object]:
    """Calculate binary classification metrics with explicit specificity."""

    y_true_arr = np.asarray(y_true).astype(int)
    y_pred_arr = np.asarray(y_pred).astype(int)

    labels = [0, 1]
    tn, fp, fn, tp = confusion_matrix(y_true_arr, y_pred_arr, labels=labels).ravel()
    sensitivity = tp / (tp + fn) if (tp + fn) else None
    specificity = tn / (tn + fp) if (tn + fp) else None
    balanced_accuracy = (
        (sensitivity + specificity) / 2.0
        if sensitivity is not None and specificity is not None
        else None
    )

    metrics: dict[str, object] = {
        "accuracy": float(accuracy_score(y_true_arr, y_pred_arr)),
        "precision": float(precision_score(y_true_arr, y_pred_arr, zero_division=0)),
        "recall": float(recall_score(y_true_arr, y_pred_arr, zero_division=0)),
        "sensitivity": float(sensitivity) if sensitivity is not None else None,
        "specificity": float(specificity) if specificity is not None else None,
        "f1": float(f1_score(y_true_arr, y_pred_arr, zero_division=0)),
        "roc_auc": None,
        "balanced_accuracy": float(balanced_accuracy) if balanced_accuracy is not None else None,
        "tn": int(tn),
        "fp": int(fp),
        "fn": int(fn),
        "tp": int(tp),
        "confusion_matrix": {
            "tn": int(tn),
            "fp": int(fp),
            "fn": int(fn),
            "tp": int(tp),
        },
    }

    if y_prob is not None:
        if np.unique(y_true_arr).size < 2:
            metrics["roc_auc"] = None
        else:
            try:
                roc_auc = float(roc_auc_score(y_true_arr, y_prob))
                metrics["roc_auc"] = roc_auc if np.isfinite(roc_auc) else None
            except ValueError:
                metrics["roc_auc"] = None

    return metrics


def binary_classification_metrics(y_true, y_pred, y_prob=None) -> dict[str, object]:
    """Backward-compatible alias for older scripts."""

    return compute_binary_classification_metrics(y_true, y_pred, y_prob)


def compute_threshold_metrics(y_true, y_prob, thresholds) -> pd.DataFrame:
    """Evaluate binary metrics across probability thresholds."""

    rows = []
    y_prob_arr = np.asarray(y_prob, dtype=float)
    for threshold in thresholds:
        threshold_value = float(threshold)
        y_pred = (y_prob_arr >= threshold_value).astype(int)
        row = compute_binary_classification_metrics(y_true, y_pred, y_prob_arr)
        row["threshold"] = threshold_value
        row.pop("confusion_matrix", None)
        rows.append(row)
    columns = [
        "threshold",
        "accuracy",
        "balanced_accuracy",
        "sensitivity",
        "specificity",
        "precision",
        "recall",
        "f1",
        "roc_auc",
        "tn",
        "fp",
        "fn",
        "tp",
    ]
    return pd.DataFrame(rows)[columns]


def choose_best_threshold(
    threshold_metrics_df: pd.DataFrame,
    optimize_for: str = "balanced_accuracy",
) -> tuple[float, dict[str, object]]:
    """Choose the best threshold from validation metrics only."""

    if optimize_for not in threshold_metrics_df.columns:
        raise ValueError(f"Metric not found in threshold table: {optimize_for}")
    candidates = threshold_metrics_df.dropna(subset=[optimize_for]).copy()
    if candidates.empty:
        raise ValueError(f"No valid threshold rows for metric: {optimize_for}")

    tie_breakers = [optimize_for, "specificity", "sensitivity", "f1"]
    sort_columns = [column for column in tie_breakers if column in candidates.columns]
    best = candidates.sort_values(sort_columns, ascending=[False] * len(sort_columns)).iloc[0]
    return float(best["threshold"]), best.to_dict()


def aggregate_image_predictions_to_subject(predictions_df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate image-level predictions to subject-level mean probabilities."""

    required = {"subject_id", "y_true", "y_prob", "y_pred", "model_name"}
    missing = sorted(required.difference(predictions_df.columns))
    if missing:
        raise ValueError(f"Prediction dataframe is missing required columns: {missing}")

    conflict_counts = predictions_df.groupby(["model_name", "subject_id"])["y_true"].nunique()
    conflicts = conflict_counts[conflict_counts > 1]
    if not conflicts.empty:
        bad_subjects = [f"{model}:{subject}" for model, subject in conflicts.index.tolist()]
        raise ValueError(f"Conflicting true labels found for subject predictions: {bad_subjects}")

    grouped = (
        predictions_df.groupby(["model_name", "subject_id"], as_index=False)
        .agg(
            y_true=("y_true", "first"),
            y_prob=("y_prob", "mean"),
            image_count=("y_prob", "size"),
        )
        .sort_values(["model_name", "subject_id"])
        .reset_index(drop=True)
    )
    grouped["y_pred_default"] = (grouped["y_prob"] >= 0.5).astype(int)
    grouped["y_pred"] = grouped["y_pred_default"]
    return grouped
