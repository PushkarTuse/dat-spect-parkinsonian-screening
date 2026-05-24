"""Audit the locally extracted NTUA Parkinson backup dataset."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.preprocessing.image_manifest import (  # noqa: E402
    build_ntua_manifest_dataframe,
    resolve_ntua_dataset_root,
    subject_image_counts,
    summarize_ntua_manifest,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset-root", default=None, help="Optional NTUA dataset root.")
    parser.add_argument("--project-root", default=str(PROJECT_ROOT), help="Project root.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    project_root = Path(args.project_root).resolve()
    dataset_root = resolve_ntua_dataset_root(project_root, args.dataset_root)

    results_dir = project_root / "experiments" / "results"
    logs_dir = project_root / "experiments" / "logs"
    results_dir.mkdir(parents=True, exist_ok=True)
    logs_dir.mkdir(parents=True, exist_ok=True)

    manifest_df = build_ntua_manifest_dataframe(dataset_root, project_root)
    summary = summarize_ntua_manifest(manifest_df, dataset_root)
    per_subject = subject_image_counts(manifest_df)

    json_path = results_dir / "ntua_dataset_audit.json"
    csv_path = results_dir / "ntua_dataset_audit.csv"
    log_path = logs_dir / "ntua_dataset_audit.log"

    json_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    per_subject.to_csv(csv_path, index=False)

    log_lines = [
        f"NTUA dataset audit run at {datetime.now().isoformat(timespec='seconds')}",
        f"dataset_root={dataset_root}",
        f"total_subjects={summary['total_subjects']}",
        f"total_pd_subjects={summary['total_pd_subjects']}",
        f"total_non_pd_subjects={summary['total_non_pd_subjects']}",
        f"total_dat_images={summary['total_dat_images']}",
        f"total_mri_images={summary['total_mri_images']}",
        f"metadata_csv_files_found={len(summary['metadata_csv_files_found'])}",
        f"unreadable_image_count={summary['unreadable_image_count']}",
        f"json_output={json_path}",
        f"csv_output={csv_path}",
    ]
    log_path.write_text("\n".join(log_lines) + "\n", encoding="utf-8")

    print("\n".join(log_lines))


if __name__ == "__main__":
    main()
