"""Image manifest utilities for folder-based research datasets."""

from __future__ import annotations

import csv
from collections import Counter, defaultdict
from pathlib import Path
from typing import Iterable

import pandas as pd
from PIL import Image, UnidentifiedImageError


IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".bmp"}


def resolve_ntua_dataset_root(project_root: str | Path, dataset_root: str | Path | None = None) -> Path:
    """Resolve the local NTUA dataset folder without assuming one extraction name."""

    if dataset_root is not None:
        root = Path(dataset_root)
        if not root.is_absolute():
            root = Path(project_root) / root
        if not root.exists():
            raise FileNotFoundError(f"NTUA dataset root does not exist: {root}")
        return root

    project_root = Path(project_root)
    candidates = [
        project_root / "data" / "raw" / "ntua" / "ntua-parkinson-dataset-master",
        project_root / "data" / "raw" / "ntua" / "ntua-parkinson-dataset",
    ]
    for candidate in candidates:
        if candidate.exists():
            return candidate
    raise FileNotFoundError(
        "Could not find NTUA dataset. Expected one of: "
        + ", ".join(str(path) for path in candidates)
    )


def _diagnosis_from_group(group_name: str) -> tuple[str, int]:
    if group_name == "PD Patients":
        return "PD", 1
    if group_name == "Non PD Patients":
        return "Non-PD", 0
    raise ValueError(f"Unrecognized NTUA diagnosis folder: {group_name}")


def _modality_from_path(path: Path) -> tuple[str, str]:
    parts = set(path.parts)
    if "0.DAT" in parts:
        return "DAT", "DaT scan"
    if "1.MRI" in parts:
        return "MRI", "MRI"
    return "unknown", "unknown"


def _read_image_size(path: Path) -> tuple[int | None, int | None, str | None]:
    try:
        with Image.open(path) as image:
            width, height = image.size
        return int(width), int(height), None
    except (OSError, UnidentifiedImageError) as exc:
        return None, None, str(exc)


def find_metadata_csvs(dataset_root: str | Path) -> list[Path]:
    """Return metadata CSV files found in the NTUA dataset folder."""

    return sorted(Path(dataset_root).rglob("*.csv"))


def load_metadata_aliases(dataset_root: str | Path) -> set[str]:
    """Load subject aliases from available NTUA CSV files.

    The dataset README states that the first column, `Alias`, refers to the
    subject id used in folder names. Some rows may have blank aliases, so those
    are ignored rather than treated as missing subjects.
    """

    aliases: set[str] = set()
    for csv_path in find_metadata_csvs(dataset_root):
        try:
            with csv_path.open("r", encoding="utf-8-sig", newline="") as handle:
                reader = csv.DictReader(handle)
                for row in reader:
                    alias = str(row.get("Alias", "")).strip()
                    if alias:
                        aliases.add(f"Subject{alias}")
        except UnicodeDecodeError:
            with csv_path.open("r", encoding="latin-1", newline="") as handle:
                reader = csv.DictReader(handle)
                for row in reader:
                    alias = str(row.get("Alias", "")).strip()
                    if alias:
                        aliases.add(f"Subject{alias}")
    return aliases


def iter_ntua_image_records(dataset_root: str | Path, project_root: str | Path) -> Iterable[dict]:
    """Yield one manifest record per image file in the NTUA folder."""

    dataset_root = Path(dataset_root)
    project_root = Path(project_root)
    metadata_aliases = load_metadata_aliases(dataset_root)

    for group_name in ("PD Patients", "Non PD Patients"):
        group_dir = dataset_root / group_name
        if not group_dir.exists():
            raise FileNotFoundError(f"Expected NTUA diagnosis folder missing: {group_dir}")

        diagnosis, diagnosis_binary = _diagnosis_from_group(group_name)
        for subject_dir in sorted(path for path in group_dir.iterdir() if path.is_dir()):
            subject_id = subject_dir.name
            image_files = sorted(
                path
                for path in subject_dir.rglob("*")
                if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS
            )
            for image_path in image_files:
                modality, image_type = _modality_from_path(image_path)
                width, height, read_error = _read_image_size(image_path)
                try:
                    relative_path = image_path.relative_to(project_root)
                except ValueError:
                    relative_path = image_path
                yield {
                    "subject_id": subject_id,
                    "diagnosis": diagnosis,
                    "diagnosis_binary": diagnosis_binary,
                    "source_folder": group_name,
                    "image_path": str(relative_path),
                    "image_type": image_type,
                    "modality": modality,
                    "file_name": image_path.name,
                    "extension": image_path.suffix.lower(),
                    "width": width,
                    "height": height,
                    "metadata_available": subject_id in metadata_aliases,
                    "split_group_id": subject_id,
                    "read_error": read_error,
                }


def build_ntua_manifest_dataframe(dataset_root: str | Path, project_root: str | Path) -> pd.DataFrame:
    """Build a deterministic NTUA image manifest dataframe."""

    records = list(iter_ntua_image_records(dataset_root, project_root))
    if not records:
        raise ValueError(f"No image files found under NTUA dataset root: {dataset_root}")

    df = pd.DataFrame.from_records(records)
    df = df.sort_values(["diagnosis_binary", "subject_id", "modality", "image_path"]).reset_index(drop=True)
    df["image_index_for_subject"] = df.groupby("subject_id").cumcount() + 1
    columns = [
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
        "read_error",
    ]
    return df[columns]


def summarize_ntua_manifest(df: pd.DataFrame, dataset_root: str | Path) -> dict:
    """Create a dataset-audit summary from an NTUA manifest dataframe."""

    subject_summary = (
        df.groupby(["subject_id", "diagnosis", "diagnosis_binary"], dropna=False)
        .agg(
            total_images=("image_path", "count"),
            dat_images=("modality", lambda values: int((values == "DAT").sum())),
            mri_images=("modality", lambda values: int((values == "MRI").sum())),
            metadata_available=("metadata_available", "max"),
            unreadable_images=("read_error", lambda values: int(values.notna().sum())),
        )
        .reset_index()
    )

    diagnosis_subjects = subject_summary.groupby("diagnosis")["subject_id"].nunique().to_dict()
    diagnosis_images = df.groupby(["diagnosis", "modality"]).size().unstack(fill_value=0).to_dict()
    extension_counts = Counter(df["extension"].dropna().tolist())
    df_with_dimensions = df.assign(
        dimension=df["width"].astype("Int64").astype(str) + "x" + df["height"].astype("Int64").astype(str)
    )
    dimension_counts = (
        df_with_dimensions
        .groupby(["modality", "dimension"])
        .size()
        .sort_values(ascending=False)
        .head(20)
        .to_dict()
    )
    dat_dimension_counts = (
        df_with_dimensions.loc[df_with_dimensions["modality"] == "DAT"]
        .groupby("dimension")
        .size()
        .sort_values(ascending=False)
        .to_dict()
    )
    mri_dimension_counts = (
        df_with_dimensions.loc[df_with_dimensions["modality"] == "MRI"]
        .groupby("dimension")
        .size()
        .sort_values(ascending=False)
        .head(20)
        .to_dict()
    )

    expected_from_readme = {
        "PD": {"DAT": 590, "MRI": 32706},
        "Non-PD": {"DAT": 330, "MRI": 10381},
    }
    actual_by_label_modality: dict[str, dict[str, int]] = defaultdict(dict)
    for (diagnosis, modality), count in df.groupby(["diagnosis", "modality"]).size().items():
        actual_by_label_modality[str(diagnosis)][str(modality)] = int(count)

    readme_delta = {}
    for diagnosis, modality_counts in expected_from_readme.items():
        readme_delta[diagnosis] = {}
        for modality, expected in modality_counts.items():
            actual = actual_by_label_modality.get(diagnosis, {}).get(modality, 0)
            readme_delta[diagnosis][modality] = {
                "expected_from_readme": expected,
                "actual_local_files": actual,
                "difference_actual_minus_expected": actual - expected,
            }

    metadata_csvs = [str(path) for path in find_metadata_csvs(dataset_root)]

    return {
        "dataset_root": str(dataset_root),
        "total_subjects": int(subject_summary["subject_id"].nunique()),
        "total_pd_subjects": int(diagnosis_subjects.get("PD", 0)),
        "total_non_pd_subjects": int(diagnosis_subjects.get("Non-PD", 0)),
        "total_images": int(len(df)),
        "total_dat_images": int((df["modality"] == "DAT").sum()),
        "total_mri_images": int((df["modality"] == "MRI").sum()),
        "metadata_csv_files_found": metadata_csvs,
        "image_extensions": dict(extension_counts),
        "label_balance_subjects": {str(k): int(v) for k, v in diagnosis_subjects.items()},
        "label_balance_images_by_modality": {
            str(k): {str(inner_key): int(inner_value) for inner_key, inner_value in v.items()}
            for k, v in diagnosis_images.items()
        },
        "top_dimensions_by_modality": {str(k): int(v) for k, v in dimension_counts.items()},
        "dat_image_dimensions": {str(k): int(v) for k, v in dat_dimension_counts.items()},
        "mri_image_dimensions_top_20": {str(k): int(v) for k, v in mri_dimension_counts.items()},
        "subjects_with_no_dat_images": subject_summary.loc[
            subject_summary["dat_images"] == 0, "subject_id"
        ].tolist(),
        "subjects_with_no_mri_images": subject_summary.loc[
            subject_summary["mri_images"] == 0, "subject_id"
        ].tolist(),
        "subjects_without_metadata": subject_summary.loc[
            ~subject_summary["metadata_available"], "subject_id"
        ].tolist(),
        "unreadable_image_count": int(df["read_error"].notna().sum()),
        "readme_expected_vs_local": readme_delta,
    }


def subject_image_counts(df: pd.DataFrame) -> pd.DataFrame:
    """Return per-subject image counts for audit CSV output."""

    return (
        df.groupby(["subject_id", "diagnosis", "diagnosis_binary"], dropna=False)
        .agg(
            total_images=("image_path", "count"),
            dat_images=("modality", lambda values: int((values == "DAT").sum())),
            mri_images=("modality", lambda values: int((values == "MRI").sum())),
            metadata_available=("metadata_available", "max"),
            unreadable_images=("read_error", lambda values: int(values.notna().sum())),
        )
        .reset_index()
        .sort_values(["diagnosis_binary", "subject_id"])
    )
