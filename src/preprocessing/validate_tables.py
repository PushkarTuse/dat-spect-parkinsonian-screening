"""Table validation helpers for audited research datasets."""

from collections.abc import Iterable

import pandas as pd


def validate_required_columns(df: pd.DataFrame, columns: Iterable[str]) -> list[str]:
    """Return missing required columns from a DataFrame.

    The function does not infer or invent dataset columns. Callers should record
    any missing or renamed fields in the dataset research documentation.
    """

    required = list(columns)
    return [column for column in required if column not in df.columns]

