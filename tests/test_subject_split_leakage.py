from __future__ import annotations

import pandas as pd

from src.data_loading.load_ntua import create_subject_wise_split


def _multi_image_manifest() -> pd.DataFrame:
    rows = []
    for label, diagnosis in [(0, "Non-PD"), (1, "PD")]:
        for subject_index in range(8):
            subject_id = f"{diagnosis}_{subject_index}"
            for image_index in range(4):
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


def test_each_subject_appears_in_exactly_one_split():
    train_df, val_df, test_df = create_subject_wise_split(
        _multi_image_manifest(), test_size=0.25, val_size=0.25, random_state=13
    )

    subject_to_split = {}
    for split_name, split_df in [("train", train_df), ("val", val_df), ("test", test_df)]:
        for subject_id in split_df["subject_id"].unique():
            assert subject_id not in subject_to_split
            subject_to_split[subject_id] = split_name

    all_subjects = set(_multi_image_manifest()["subject_id"])
    assert set(subject_to_split) == all_subjects
