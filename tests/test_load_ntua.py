from __future__ import annotations

import pandas as pd
import pytest

from src.data_loading.load_ntua import (
    create_subject_wise_split,
    load_ntua_manifest,
    validate_ntua_manifest,
)


def _manifest_df(subject_count_per_class: int = 6) -> pd.DataFrame:
    rows = []
    for label, diagnosis in [(0, "Non-PD"), (1, "PD")]:
        for subject_index in range(subject_count_per_class):
            subject_id = f"{diagnosis.replace('-', '')}_{subject_index}"
            for image_index in range(2):
                rows.append(
                    {
                        "subject_id": subject_id,
                        "diagnosis": diagnosis,
                        "diagnosis_binary": label,
                        "source_folder": diagnosis,
                        "image_path": f"{subject_id}/{image_index}.png",
                        "image_type": "DaT scan",
                        "modality": "DAT",
                        "file_name": f"{image_index}.png",
                        "extension": ".png",
                        "width": 128,
                        "height": 128,
                        "image_index_for_subject": image_index + 1,
                        "metadata_available": True,
                        "split_group_id": subject_id,
                    }
                )
    return pd.DataFrame(rows)


def test_load_ntua_manifest_loads_valid_csv(monkeypatch):
    monkeypatch.setattr("pathlib.Path.exists", lambda _path: True)
    monkeypatch.setattr("pandas.read_csv", lambda _path: _manifest_df())
    loaded = load_ntua_manifest("valid_manifest.csv")
    assert len(loaded) == 24


def test_validate_ntua_manifest_accepts_required_columns():
    validate_ntua_manifest(_manifest_df())


def test_missing_required_columns_raise_value_error():
    df = _manifest_df().drop(columns=["split_group_id"])
    with pytest.raises(ValueError, match="missing required columns"):
        validate_ntua_manifest(df)


def test_create_subject_wise_split_returns_train_val_test_without_overlap():
    train_df, val_df, test_df = create_subject_wise_split(
        _manifest_df(), test_size=0.2, val_size=0.2, random_state=7
    )
    assert not train_df.empty
    assert not val_df.empty
    assert not test_df.empty

    train_subjects = set(train_df["subject_id"])
    val_subjects = set(val_df["subject_id"])
    test_subjects = set(test_df["subject_id"])
    assert train_subjects.isdisjoint(val_subjects)
    assert train_subjects.isdisjoint(test_subjects)
    assert val_subjects.isdisjoint(test_subjects)
