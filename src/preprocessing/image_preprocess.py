"""Simple image preprocessing for backup dataset experiments."""

from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image


def load_grayscale_image(path: str | Path) -> np.ndarray:
    """Load an image as a grayscale NumPy array."""

    with Image.open(path) as image:
        grayscale = image.convert("L")
        return np.asarray(grayscale, dtype=np.float32)


def resize_image(image: np.ndarray, size: tuple[int, int] = (224, 224)) -> np.ndarray:
    """Resize a grayscale image to a stable model input size."""

    pil_image = Image.fromarray(np.asarray(image, dtype=np.uint8), mode="L")
    resized = pil_image.resize(size, Image.Resampling.BILINEAR)
    return np.asarray(resized, dtype=np.float32)


def normalize_image(image: np.ndarray) -> np.ndarray:
    """Normalize image intensity to [0, 1] without assuming medical units."""

    arr = np.asarray(image, dtype=np.float32)
    minimum = float(np.nanmin(arr))
    maximum = float(np.nanmax(arr))
    if not np.isfinite(minimum) or not np.isfinite(maximum) or maximum == minimum:
        return np.zeros_like(arr, dtype=np.float32)
    return ((arr - minimum) / (maximum - minimum)).astype(np.float32)


def preprocess_image(path: str | Path, size: tuple[int, int] = (224, 224)) -> np.ndarray:
    """Load, resize, and normalize a grayscale image."""

    image = load_grayscale_image(path)
    image = resize_image(image, size=size)
    return normalize_image(image)
