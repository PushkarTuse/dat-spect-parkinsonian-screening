"""Build a subject-aware image manifest for the NTUA backup dataset."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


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
    manifest_df.to_csv(output_path, index=False)

    print(f"manifest_output={output_path}")
    print(f"rows={len(manifest_df)}")
    print(f"subjects={manifest_df['subject_id'].nunique()}")
    print(f"dat_images={(manifest_df['modality'] == 'DAT').sum()}")
    print(f"mri_images={(manifest_df['modality'] == 'MRI').sum()}")


if __name__ == "__main__":
    main()
