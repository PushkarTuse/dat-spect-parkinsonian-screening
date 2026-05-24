"""Handcrafted image features for NTUA backup experiments."""

from __future__ import annotations

import numpy as np

from src.features.basic_asymmetry import compute_left_right_asymmetry


def extract_basic_image_features(image: np.ndarray) -> dict[str, float]:
    """Extract simple grayscale intensity and half-image asymmetry features."""

    arr = np.asarray(image, dtype=np.float32)
    if arr.ndim != 2:
        raise ValueError(f"Expected a 2D grayscale image, got shape {arr.shape}")

    height, width = arr.shape
    midpoint = width // 2
    row_start = height // 4
    row_end = height - row_start
    col_start = width // 4
    col_end = width - col_start

    center = arr[row_start:row_end, col_start:col_end]
    left_half = arr[:, :midpoint]
    right_half = arr[:, midpoint:]

    left_mean = float(np.nanmean(left_half))
    right_mean = float(np.nanmean(right_half))
    denominator = right_mean if right_mean != 0 else np.nan

    return {
        "mean_intensity": float(np.nanmean(arr)),
        "std_intensity": float(np.nanstd(arr)),
        "min_intensity": float(np.nanmin(arr)),
        "max_intensity": float(np.nanmax(arr)),
        "center_region_mean": float(np.nanmean(center)),
        "left_half_mean": left_mean,
        "right_half_mean": right_mean,
        "left_right_difference": float(left_mean - right_mean),
        "left_right_ratio": float(left_mean / denominator) if np.isfinite(denominator) else float("nan"),
        "approx_asymmetry_index": compute_left_right_asymmetry(left_mean, right_mean),
    }


def feature_names() -> list[str]:
    """Return the stable feature order used by baseline scripts."""

    return [
        "mean_intensity",
        "std_intensity",
        "min_intensity",
        "max_intensity",
        "center_region_mean",
        "left_half_mean",
        "right_half_mean",
        "left_right_difference",
        "left_right_ratio",
        "approx_asymmetry_index",
    ]
