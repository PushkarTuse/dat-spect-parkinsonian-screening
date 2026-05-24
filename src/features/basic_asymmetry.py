"""Approximate image-level asymmetry utilities.

These functions operate on image halves. They are not clinical striatal ROI
asymmetry measurements and should not be described that way.
"""

from __future__ import annotations

import numpy as np


def compute_left_right_asymmetry(left_value: float, right_value: float) -> float:
    """Compute absolute asymmetry between two scalar values."""

    left = float(left_value)
    right = float(right_value)
    denominator = (left + right) / 2.0
    if not np.isfinite(denominator) or denominator == 0:
        return float("nan")
    return float(abs(left - right) / denominator)


def compute_image_half_asymmetry(image: np.ndarray) -> float:
    """Compute approximate asymmetry from left and right image halves."""

    arr = np.asarray(image, dtype=np.float32)
    if arr.ndim != 2:
        raise ValueError(f"Expected a 2D grayscale image, got shape {arr.shape}")
    midpoint = arr.shape[1] // 2
    left_mean = float(np.nanmean(arr[:, :midpoint]))
    right_mean = float(np.nanmean(arr[:, midpoint:]))
    return compute_left_right_asymmetry(left_mean, right_mean)
