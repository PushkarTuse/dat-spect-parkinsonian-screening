from __future__ import annotations

import pandas as pd

from src.evaluation.evaluate_classification import (
    aggregate_image_predictions_to_subject,
    compute_binary_classification_metrics,
    compute_threshold_metrics,
)


def test_binary_metrics_include_core_fields_and_specificity():
    metrics = compute_binary_classification_metrics(
        y_true=[0, 0, 1, 1],
        y_pred=[0, 1, 1, 1],
        y_prob=[0.1, 0.7, 0.8, 0.9],
    )
    assert metrics["accuracy"] == 0.75
    assert metrics["specificity"] == 0.5
    assert metrics["sensitivity"] == 1.0
    assert metrics["balanced_accuracy"] == 0.75
    assert metrics["tn"] == 1
    assert metrics["fp"] == 1
    assert metrics["fn"] == 0
    assert metrics["tp"] == 2
    assert metrics["confusion_matrix"] == {"tn": 1, "fp": 1, "fn": 0, "tp": 2}
    assert metrics["roc_auc"] == 1.0


def test_roc_auc_returns_none_for_one_class_true_labels():
    metrics = compute_binary_classification_metrics(
        y_true=[1, 1, 1],
        y_pred=[1, 1, 1],
        y_prob=[0.8, 0.7, 0.9],
    )
    assert metrics["roc_auc"] is None


def test_threshold_metrics_returns_one_row_per_threshold():
    table = compute_threshold_metrics([0, 1, 1], [0.2, 0.4, 0.8], [0.3, 0.5])
    assert list(table["threshold"]) == [0.3, 0.5]
    assert "specificity" in table.columns


def test_aggregate_image_predictions_to_subject_mean_probability():
    predictions = pd.DataFrame(
        {
            "model_name": ["rf", "rf", "rf"],
            "subject_id": ["s1", "s1", "s2"],
            "y_true": [1, 1, 0],
            "y_prob": [0.8, 0.6, 0.2],
            "y_pred": [1, 1, 0],
        }
    )
    aggregated = aggregate_image_predictions_to_subject(predictions)
    s1 = aggregated.loc[aggregated["subject_id"] == "s1"].iloc[0]
    assert s1["image_count"] == 2
    assert s1["y_prob"] == 0.7
    assert s1["y_pred_default"] == 1
