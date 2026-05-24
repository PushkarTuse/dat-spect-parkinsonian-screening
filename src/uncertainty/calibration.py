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


def reliability_bins(y_true, y_prob, n_bins: int = 10) -> list[dict[str, float | int | None]]:
    """Summarize accuracy and confidence in fixed probability bins."""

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
        else:
            accuracy = None
            mean_confidence = None
        summaries.append(
            {
                "bin_index": index,
                "bin_low": float(low),
                "bin_high": float(high),
                "count": count,
                "accuracy": accuracy,
                "mean_confidence": mean_confidence,
            }
        )
    return summaries


def expected_calibration_error(y_true, y_prob, n_bins: int = 10) -> float:
    """Compute expected calibration error from reliability bins."""

    bins = reliability_bins(y_true, y_prob, n_bins=n_bins)
    total = sum(int(item["count"]) for item in bins)
    if total == 0:
        return float("nan")

    ece = 0.0
    for item in bins:
        count = int(item["count"])
        if count == 0 or item["accuracy"] is None or item["mean_confidence"] is None:
            continue
        ece += (count / total) * abs(float(item["accuracy"]) - float(item["mean_confidence"]))
    return float(ece)


def confidence_distribution(y_prob) -> dict[str, float]:
    """Return descriptive statistics for prediction confidence."""

    conf = confidence_score(y_prob)
    return {
        "min": float(np.min(conf)),
        "max": float(np.max(conf)),
        "mean": float(np.mean(conf)),
        "median": float(np.median(conf)),
        "std": float(np.std(conf)),
    }
