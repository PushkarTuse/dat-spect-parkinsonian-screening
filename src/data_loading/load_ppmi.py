"""Utilities for loading approved PPMI tables.

This module does not assume PPMI files exist. It only provides small helpers
for future audited data access.
"""

from pathlib import Path

import pandas as pd


def load_csv(path: str | Path) -> pd.DataFrame:
    """Load a CSV file from an explicit path.

    Parameters
    ----------
    path:
        Path to an approved local CSV file.

    Returns
    -------
    pandas.DataFrame
        Loaded table.

    Raises
    ------
    FileNotFoundError
        If the file is not present locally.
    ValueError
        If the path does not point to a CSV file.
    """

    csv_path = Path(path)
    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file does not exist: {csv_path}")
    if csv_path.suffix.lower() != ".csv":
        raise ValueError(f"Expected a .csv file, got: {csv_path}")
    return pd.read_csv(csv_path)

