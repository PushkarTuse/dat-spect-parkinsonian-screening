from __future__ import annotations

import math

import numpy as np

from src.features.basic_asymmetry import (
    compute_image_half_asymmetry,
    compute_left_right_asymmetry,
)


def test_equal_values_return_zero_asymmetry():
    assert compute_left_right_asymmetry(4.0, 4.0) == 0.0


def test_left_greater_than_right_returns_positive_value():
    assert compute_left_right_asymmetry(6.0, 3.0) > 0


def test_right_greater_than_left_returns_positive_value():
    assert compute_left_right_asymmetry(3.0, 6.0) > 0


def test_zero_denominator_returns_nan():
    assert math.isnan(compute_left_right_asymmetry(0.0, 0.0))


def test_nan_input_returns_nan():
    assert math.isnan(compute_left_right_asymmetry(np.nan, 1.0))


def test_image_half_asymmetry_uses_image_halves():
    image = np.array([[1, 1, 3, 3], [1, 1, 3, 3]], dtype=float)
    assert compute_image_half_asymmetry(image) > 0
