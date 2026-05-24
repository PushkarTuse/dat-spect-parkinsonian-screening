"""Feature utilities for left-right DaT SPECT ROI asymmetry."""

from __future__ import annotations

import numpy as np
import pandas as pd


def calculate_asymmetry_index(left, right):
    """Calculate absolute left-right asymmetry.

    Formula: abs(left - right) / mean(left, right).

    Missing values and zero denominators return NaN. The function accepts
    numeric scalars, NumPy arrays, or pandas Series.
    """

    left_values = np.asarray(left, dtype=float)
    right_values = np.asarray(right, dtype=float)
    denominator = (left_values + right_values) / 2.0

    with np.errstate(divide="ignore", invalid="ignore"):
        result = np.abs(left_values - right_values) / denominator

    result = np.where(np.isfinite(result) & (denominator != 0), result, np.nan)

    if np.isscalar(left) and np.isscalar(right):
        return float(result)
    if isinstance(left, pd.Series):
        return pd.Series(result, index=left.index, name=left.name)
    return result

