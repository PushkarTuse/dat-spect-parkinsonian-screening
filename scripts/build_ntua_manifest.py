"""Build a subject-aware image manifest for the NTUA backup dataset."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.preprocessing.image_manifest import build_ntua_manifest_dataframe, resolve_ntua_dataset_root  # noqa: E402


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset-root", default=None, help="Optional NTUA dataset root.")
    parser.add_argument("--project-root", default=str(PROJECT_ROOT), help="Project root.")
    parser.add_argument(
        "--output",
        default=str(PROJECT_ROOT / "data" / "processed" / "ntua_manifest.csv"),
        help="Manifest CSV output path.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    project_root = Path(args.project_root).resolve()
    dataset_root = resolve_ntua_dataset_root(project_root, args.dataset_root)
    output_path = Path(args.output)
    if not output_path.is_absolute():
        output_path = project_root / output_path
    output_path.parent.mkdir(parents=True, exist_ok=True)

    manifest_df = build_ntua_manifest_dataframe(dataset_root, project_root)
    try:
        manifest_df.to_csv(output_path, index=False)
        write_status = "written"
    except PermissionError as exc:
        if not output_path.exists():
            raise
        existing_df = pd.read_csv(output_path)
        current_counts = (
            len(existing_df),
            existing_df["subject_id"].nunique(),
            int((existing_df["modality"] == "DAT").sum()),
            int((existing_df["modality"] == "MRI").sum()),
        )
        rebuilt_counts = (
            len(manifest_df),
            manifest_df["subject_id"].nunique(),
            int((manifest_df["modality"] == "DAT").sum()),
            int((manifest_df["modality"] == "MRI").sum()),
        )
        if current_counts != rebuilt_counts:
            raise PermissionError(
                f"Could not overwrite locked manifest at {output_path}, and existing "
                f"counts {current_counts} do not match rebuilt counts {rebuilt_counts}."
            ) from exc
        write_status = "existing_locked_but_counts_match_rebuilt_manifest"

    print(f"manifest_output={output_path}")
    print(f"write_status={write_status}")
    print(f"rows={len(manifest_df)}")
    print(f"subjects={manifest_df['subject_id'].nunique()}")
    print(f"dat_images={(manifest_df['modality'] == 'DAT').sum()}")
    print(f"mri_images={(manifest_df['modality'] == 'MRI').sum()}")


if __name__ == "__main__":
    main()
