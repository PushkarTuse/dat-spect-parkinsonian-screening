"""Evaluation metrics for audited classification experiments."""

from __future__ import annotations

import numpy as np
from sklearn.metrics import accuracy_score, f1_score, recall_score, roc_auc_score


def _binary_specificity(y_true, y_pred):
    labels = np.unique(np.concatenate([np.asarray(y_true), np.asarray(y_pred)]))
    if len(labels) != 2:
        return None

    negative_label = labels[0]
    y_true_arr = np.asarray(y_true)
    y_pred_arr = np.asarray(y_pred)
    true_negative = np.sum((y_true_arr == negative_label) & (y_pred_arr == negative_label))
    false_positive = np.sum((y_true_arr == negative_label) & (y_pred_arr != negative_label))
    denominator = true_negative + false_positive
    if denominator == 0:
        return None
    return float(true_negative / denominator)


def basic_classification_metrics(y_true, y_pred, y_prob=None) -> dict[str, float | None]:
    """Calculate basic classification metrics without inventing results.

    `y_prob` is optional and should contain probabilities for the positive class
    in binary classification, or a probability matrix for multiclass ROC AUC.
    """

    labels = np.unique(np.concatenate([np.asarray(y_true), np.asarray(y_pred)]))
    is_binary = len(labels) == 2
    positive_label = labels[-1] if is_binary else None
    average = "binary" if is_binary else "macro"

    metrics: dict[str, float | None] = {
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "f1": float(
            f1_score(
                y_true,
                y_pred,
                average=average,
                pos_label=positive_label,
                zero_division=0,
            )
        ),
        "sensitivity": float(
            recall_score(
                y_true,
                y_pred,
                average=average,
                pos_label=positive_label,
                zero_division=0,
            )
        ),
        "specificity": _binary_specificity(y_true, y_pred),
        "roc_auc": None,
    }

    if y_prob is not None:
        try:
            if is_binary and np.asarray(y_prob).ndim == 1:
                y_true_binary = np.asarray(y_true) == positive_label
                metrics["roc_auc"] = float(roc_auc_score(y_true_binary, y_prob))
            else:
                metrics["roc_auc"] = float(
                    roc_auc_score(y_true, y_prob, multi_class="ovr")
                )
        except ValueError:
            metrics["roc_auc"] = None

    return metrics
