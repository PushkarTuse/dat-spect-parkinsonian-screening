"""Loading and split utilities for the NTUA Parkinson backup dataset."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split


REQUIRED_NTUA_MANIFEST_COLUMNS = {
    "subject_id",
    "diagnosis",
    "diagnosis_binary",
    "source_folder",
    "image_path",
    "image_type",
    "modality",
    "file_name",
    "extension",
    "width",
    "height",
    "image_index_for_subject",
    "metadata_available",
    "split_group_id",
}


def load_ntua_manifest(manifest_path: str | Path) -> pd.DataFrame:
    """Load the generated NTUA manifest CSV."""

    path = Path(manifest_path)
    if not path.exists():
        raise FileNotFoundError(f"NTUA manifest not found: {path}")
    df = pd.read_csv(path)
    validate_ntua_manifest(df)
    return df


def validate_ntua_manifest(df: pd.DataFrame) -> None:
    """Validate required fields and basic label consistency."""

    missing = sorted(REQUIRED_NTUA_MANIFEST_COLUMNS.difference(df.columns))
    if missing:
        raise ValueError(f"NTUA manifest is missing required columns: {missing}")

    if df.empty:
        raise ValueError("NTUA manifest is empty.")

    invalid_labels = sorted(set(df["diagnosis_binary"].dropna().unique()).difference({0, 1}))
    if invalid_labels:
        raise ValueError(f"NTUA diagnosis_binary must be 0/1, found: {invalid_labels}")

    subject_label_counts = df.groupby("subject_id")["diagnosis_binary"].nunique()
    conflicting_subjects = subject_label_counts[subject_label_counts > 1].index.tolist()
    if conflicting_subjects:
        raise ValueError(f"Subjects with conflicting labels found: {conflicting_subjects}")

    if df["split_group_id"].isna().any():
        raise ValueError("split_group_id contains missing values.")


def get_subject_level_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Summarize image counts and labels at subject level."""

    validate_ntua_manifest(df)
    return (
        df.groupby(["subject_id", "split_group_id", "diagnosis", "diagnosis_binary"], dropna=False)
        .agg(
            total_images=("image_path", "count"),
            dat_images=("modality", lambda values: int((values == "DAT").sum())),
            mri_images=("modality", lambda values: int((values == "MRI").sum())),
            metadata_available=("metadata_available", "max"),
        )
        .reset_index()
        .sort_values("subject_id")
    )


def _stratify_or_none(subjects: pd.DataFrame) -> pd.Series | None:
    counts = subjects["diagnosis_binary"].value_counts()
    if len(counts) < 2 or (counts < 2).any():
        return None
    return subjects["diagnosis_binary"]


def _assert_no_subject_leakage(*splits: pd.DataFrame) -> None:
    subject_sets = [set(split["split_group_id"].astype(str)) for split in splits]
    names = ["train", "val", "test"]
    for i, left in enumerate(subject_sets):
        for j, right in enumerate(subject_sets):
            if i >= j:
                continue
            overlap = sorted(left.intersection(right))
            if overlap:
                raise ValueError(
                    f"Subject leakage detected between {names[i]} and {names[j]}: {overlap}"
                )


def create_subject_wise_split(
    df: pd.DataFrame,
    test_size: float = 0.2,
    val_size: float = 0.2,
    random_state: int = 42,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Split rows by subject so all images from one subject stay together."""

    validate_ntua_manifest(df)
    if not (0 < test_size < 1):
        raise ValueError("test_size must be between 0 and 1.")
    if not (0 <= val_size < 1):
        raise ValueError("val_size must be between 0 and 1.")
    if test_size + val_size >= 1:
        raise ValueError("test_size + val_size must be less than 1.")

    subjects = get_subject_level_summary(df)[["split_group_id", "diagnosis_binary"]].drop_duplicates()
    if subjects["diagnosis_binary"].nunique() < 2:
        raise ValueError("Subject-wise split requires at least two diagnosis classes.")

    train_val_subjects, test_subjects = train_test_split(
        subjects,
        test_size=test_size,
        random_state=random_state,
        stratify=_stratify_or_none(subjects),
    )

    if val_size > 0:
        relative_val_size = val_size / (1.0 - test_size)
        train_subjects, val_subjects = train_test_split(
            train_val_subjects,
            test_size=relative_val_size,
            random_state=random_state,
            stratify=_stratify_or_none(train_val_subjects),
        )
    else:
        train_subjects = train_val_subjects
        val_subjects = train_val_subjects.iloc[0:0]

    train_ids = set(train_subjects["split_group_id"].astype(str))
    val_ids = set(val_subjects["split_group_id"].astype(str))
    test_ids = set(test_subjects["split_group_id"].astype(str))

    split_group = df["split_group_id"].astype(str)
    train_df = df.loc[split_group.isin(train_ids)].copy()
    val_df = df.loc[split_group.isin(val_ids)].copy()
    test_df = df.loc[split_group.isin(test_ids)].copy()

    _assert_no_subject_leakage(train_df, val_df, test_df)

    return train_df.reset_index(drop=True), val_df.reset_index(drop=True), test_df.reset_index(drop=True)
