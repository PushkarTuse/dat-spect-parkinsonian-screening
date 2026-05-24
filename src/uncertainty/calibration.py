"""Uncertainty and calibration utilities for audited prediction outputs."""

from __future__ import annotations

import numpy as np
from sklearn.metrics import brier_score_loss


class TemperatureScalingNotFittedError(RuntimeError):
    """Raised when a temperature scaling model is used before fitting."""


def _positive_class_probability(y_prob) -> np.ndarray:
    probs = np.asarray(y_prob, dtype=float)
    if probs.ndim == 1:
        return probs
    if probs.ndim == 2 and probs.shape[1] >= 2:
        return probs[:, 1]
    raise ValueError("Expected a 1D positive-class probability array or a 2D probability matrix.")


def probability_entropy(y_prob) -> np.ndarray:
    """Compute predictive entropy from class probabilities."""

    probs = np.asarray(y_prob, dtype=float)
    if probs.ndim == 1:
        probs = np.column_stack([1.0 - probs, probs])
    probs = np.clip(probs, 1e-12, 1.0)
    return -np.sum(probs * np.log(probs), axis=1)


def confidence_score(y_prob) -> np.ndarray:
    """Return max class probability for each prediction."""

    probs = np.asarray(y_prob, dtype=float)
    if probs.ndim == 1:
        probs = np.column_stack([1.0 - probs, probs])
    return np.max(probs, axis=1)


def brier_score(y_true, y_prob) -> float:
    """Compute binary Brier score for positive-class probabilities."""

    return float(brier_score_loss(np.asarray(y_true).astype(int), _positive_class_probability(y_prob)))


def calibration_bins(y_true, y_prob, n_bins: int = 10) -> list[dict[str, float | int | None]]:
    """Summarize calibration by confidence bins."""

    if n_bins <= 0:
        raise ValueError("n_bins must be positive.")

    y_true_arr = np.asarray(y_true).astype(int)
    prob_pos = _positive_class_probability(y_prob)
    pred = (prob_pos >= 0.5).astype(int)
    conf = np.maximum(prob_pos, 1.0 - prob_pos)

    bins = np.linspace(0.0, 1.0, n_bins + 1)
    summaries: list[dict[str, float | int | None]] = []
    for index in range(n_bins):
        low = bins[index]
        high = bins[index + 1]
        if index == n_bins - 1:
            mask = (conf >= low) & (conf <= high)
        else:
            mask = (conf >= low) & (conf < high)

        count = int(mask.sum())
        if count:
            accuracy = float(np.mean(pred[mask] == y_true_arr[mask]))
            mean_confidence = float(np.mean(conf[mask]))
            gap = abs(mean_confidence - accuracy)
        else:
            accuracy = None
            mean_confidence = None
            gap = None
        summaries.append(
            {
                "bin_id": index,
                "bin_lower": float(low),
                "bin_upper": float(high),
                "count": count,
                "mean_confidence": mean_confidence,
                "accuracy": accuracy,
                "gap": gap,
            }
        )
    return summaries


def reliability_bins(y_true, y_prob, n_bins: int = 10) -> list[dict[str, float | int | None]]:
    """Backward-compatible alias for calibration bin summaries."""

    return calibration_bins(y_true, y_prob, n_bins=n_bins)


def expected_calibration_error(y_true, y_prob, n_bins: int = 10) -> float:
    """Compute expected calibration error from reliability bins."""

    bins = calibration_bins(y_true, y_prob, n_bins=n_bins)
    total = sum(int(item["count"]) for item in bins)
    if total == 0:
        return float("nan")

    ece = 0.0
    for item in bins:
        count = int(item["count"])
        if count == 0 or item["gap"] is None:
            continue
        ece += (count / total) * float(item["gap"])
    return float(ece)


def confidence_summary(y_prob) -> dict[str, float | int]:
    """Return descriptive statistics for prediction confidence."""

    conf = confidence_score(y_prob)
    return {
        "min_confidence": float(np.min(conf)),
        "max_confidence": float(np.max(conf)),
        "mean_confidence": float(np.mean(conf)),
        "median_confidence": float(np.median(conf)),
        "low_confidence_count": int(np.sum(conf < 0.60)),
        "medium_confidence_count": int(np.sum((conf >= 0.60) & (conf <= 0.80))),
        "high_confidence_count": int(np.sum(conf > 0.80)),
    }


def confidence_distribution(y_prob) -> dict[str, float | int]:
    """Backward-compatible alias for confidence summaries."""

    summary = confidence_summary(y_prob)
    return {
        "min": summary["min_confidence"],
        "max": summary["max_confidence"],
        "mean": summary["mean_confidence"],
        "median": summary["median_confidence"],
        "low_confidence_count": summary["low_confidence_count"],
        "medium_confidence_count": summary["medium_confidence_count"],
        "high_confidence_count": summary["high_confidence_count"],
    }
