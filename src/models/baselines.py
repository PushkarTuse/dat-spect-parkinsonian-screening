"""Baseline model utilities.

No model training is run in this scaffold. Functions here prepare safe,
subject-wise splits for later audited experiments.
"""

from __future__ import annotations

import pandas as pd
from sklearn.model_selection import train_test_split


def split_subjectwise(
    df: pd.DataFrame,
    subject_col: str,
    test_size: float = 0.2,
    random_state: int = 42,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Split a table by subject ID to reduce leakage risk.

    Parameters
    ----------
    df:
        Input subject- or visit-level table.
    subject_col:
        Column containing stable subject identifiers.
    test_size:
        Fraction of unique subjects assigned to test data.
    random_state:
        Reproducibility seed for the split.
    """

    if subject_col not in df.columns:
        raise ValueError(f"Missing subject column: {subject_col}")

    subjects = pd.Series(df[subject_col].dropna().unique())
    if subjects.empty:
        raise ValueError("No non-missing subject identifiers available.")

    train_subjects, test_subjects = train_test_split(
        subjects,
        test_size=test_size,
        random_state=random_state,
    )

    train_df = df[df[subject_col].isin(train_subjects)].copy()
    test_df = df[df[subject_col].isin(test_subjects)].copy()
    return train_df, test_df

