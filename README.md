# Interpretable DaT SPECT Screening for Parkinsonian Patterns

This repository is the planning and execution base for a reproducible medical AI study on dopamine transporter SPECT (DaT SPECT / DaTSCAN) for Parkinsonian pattern screening.

The project is intentionally framed as screening-support research. It is not a diagnostic device, not a clinical decision replacement, and not a claim of definitive Parkinson's disease diagnosis.

## Project Goal

Build a publication-grade DaT SPECT analysis pipeline that can eventually produce:

1. Parkinsonian pattern classification
2. ROI-level or region-linked explanation
3. Hemispheric asymmetry metrics
4. Confidence and uncertainty estimates
5. Severity-linked interpretation when suitable clinical labels are available

The scientific question is whether interpretable, region-aware machine learning on DaT SPECT can support early Parkinsonian screening without hiding clinically relevant signal behind an opaque model.

## Candidate USPs

### USP 1

An integrated DaT SPECT analysis framework for Parkinsonian disorder screening that combines automated classification, ROI-guided explainability, and severity-linked interpretation in one workflow.

### USP 2

A region-weighted interpretable ANN framework for DaT SPECT analysis that combines ROI extraction or ROI-derived feature use, hemispheric asymmetry quantification, uncertainty-aware prediction, and severity estimation for early Parkinsonian pattern screening.

## Current Research Decision Status

The documentation phase does not support shipping USP 1 or USP 2 unchanged.

The current decision is to keep the project direction as a narrowed merge:

- Keep the clinical story from USP 1: one reproducible workflow for screening support.
- Keep the measurable feature logic from USP 2: bilateral striatal features, explicit asymmetry, and calibrated uncertainty.
- Treat severity estimation as conditional rather than mandatory. It stays only if visit-matched MDS-UPDRS coverage is adequate after dataset audit.
- Treat raw-image explainability as secondary. The first defensible path is table-based or semi-quantitative DaT SPECT analysis.

The primary claim should be region-aware, uncertainty-calibrated screening support, not "first ANN on DaT SPECT" and not "end-to-end diagnosis."

## Dataset Shortlist

### Primary dataset target

- **PPMI**: [https://www.ppmi-info.org/access-data-specimens/download-data/](https://www.ppmi-info.org/access-data-specimens/download-data/)
  - Best fit for the intended paper because it combines DaTSCAN imaging with clinical follow-up and MDS-UPDRS-related assessments.
  - Request/access based. No local PPMI files are currently stored in this repository.

### Open backup

- **NTUA Parkinson Dataset**: [https://github.com/ails-lab/ntua-parkinson-dataset](https://github.com/ails-lab/ntua-parkinson-dataset)
  - Publicly reachable GitHub-hosted dataset with DaT scan images and some CSV-based clinical descriptors.
  - Useful as a backup or ingestion-test dataset.
  - Too small and weakly characterized to replace PPMI as the main publication dataset.

### Reference-only supporting datasets

- **Japanese multicenter healthy control database**: [https://pmc.ncbi.nlm.nih.gov/articles/PMC5993845/](https://pmc.ncbi.nlm.nih.gov/articles/PMC5993845/)
- **ENC-DAT normal control database context**: [https://pmc.ncbi.nlm.nih.gov/articles/PMC5272851/](https://pmc.ncbi.nlm.nih.gov/articles/PMC5272851/)

These are useful for normalization, asymmetry framing, or reference values, but not sufficient as standalone datasets for the planned paper.

## Literature Review Status

The literature review has been narrowed to real DaT SPECT work rather than generic Parkinson AI.

The closest overlap now comes from:

- SBR-based classification on PPMI
- CNN-based PD vs control classification on DaTscan images
- explainable DAT-SPECT classification using LIME or layer-wise relevance propagation
- outcome or progression prediction linked to UPDRS
- asymmetry analysis using FP-CIT SPECT
- recent uncertainty-aware classification work in clinically uncertain parkinsonian syndromes

This means the project should not claim novelty in classification alone, explainability alone, or severity linkage alone.

## Final Planned Direction

Unless the actual PPMI audit contradicts it, the recommended Phase 2 scope is:

1. Start with PPMI-derived DaTscan analysis tables if they are available after access approval.
2. Use bilateral caudate and putamen uptake features plus derived asymmetry indices as the first reproducible feature layer.
3. Benchmark classical models and an interpretable region-aware neural baseline on tabular ROI features.
4. Make calibrated uncertainty a primary contribution rather than a cosmetic add-on.
5. Keep severity estimation as a secondary endpoint that can be removed if label completeness is weak.
6. Treat raw-image explainability and full ROI extraction as an extension only after the table-based pipeline is stable.

## NTUA Backup Development Route

While PPMI access is pending, the local NTUA Parkinson Dataset is being used only as an open backup development dataset. It supports ingestion, manifest generation, subject-wise splitting, handcrafted DaT image features, and basic classifier/calibration plumbing.

It does **not** replace PPMI for the final paper. NTUA has a smaller cohort, weaker clinical linkage, no PPMI-style derived DaTscan/SBR tables, and no publication-grade severity plan for this project.

Local dataset path currently detected:

```text
data/raw/ntua/ntua-parkinson-dataset-master
```

Standard commands:

```powershell
python scripts/audit_ntua_dataset.py
python scripts/build_ntua_manifest.py
python scripts/run_ntua_configured_baseline.py
python -m pytest tests
```

On this machine, the default `python` is Python 3.14 and did not have compatible `scikit-learn` wheels available. The pipeline was verified with the bundled Python 3.12 runtime:

```powershell
& 'C:\Users\Pushakar\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe' -B scripts\audit_ntua_dataset.py
& 'C:\Users\Pushakar\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe' -B scripts\build_ntua_manifest.py
& 'C:\Users\Pushakar\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe' -B scripts\run_ntua_configured_baseline.py
```

Generated outputs:

- `experiments/results/ntua_dataset_audit.json`
- `experiments/results/ntua_dataset_audit.csv`
- `experiments/logs/ntua_dataset_audit.log`
- `data/processed/ntua_manifest.csv`
- `experiments/results/ntua_feature_table.csv`
- `experiments/results/ntua_baseline_predictions.csv`
- `experiments/results/ntua_subject_predictions.csv`
- `experiments/results/ntua_baseline_metrics.json`
- `experiments/results/ntua_model_comparison.csv`
- `experiments/results/ntua_threshold_analysis.csv`
- `experiments/results/ntua_calibration_report.json`

Any NTUA baseline metrics are development checks only. They are not final publication claims.

## Phase 3: NTUA Reliable Baseline Track

Phase 3 makes the NTUA backup pipeline repeatable and auditable. The baseline run is now config-driven through `experiments/configs/ntua_backup_baseline.yaml`, splits only by subject, handles class imbalance with balanced model weights, tunes thresholds on validation subjects only, and reports specificity instead of hiding it.

The configured runner writes a model comparison table, validation threshold analysis, subject-level predictions, and calibration report. These outputs are meant to detect failure modes, not to claim clinical utility.

Current Phase 3 finding:

- Validation-selected thresholds were `0.45` for logistic regression and `0.40` for random forest.
- Random forest validation subject-level balanced accuracy improved to `0.75`, but held-out test subject-level specificity remained `0.0`.
- Logistic regression default subject-level threshold had test specificity `0.5`, but its validation-selected threshold did not generalize.

This confirms that NTUA is useful for pipeline reliability work, but not enough for final publication validation.

## Documentation Map

- [D:\ANN for Early Neurological Detection\dat-spect-parkinsonian-screening\docs\DATASET_RESEARCH.md](D:\ANN for Early Neurological Detection\dat-spect-parkinsonian-screening\docs\DATASET_RESEARCH.md): dataset fit, access status, and acquisition strategy
- [D:\ANN for Early Neurological Detection\dat-spect-parkinsonian-screening\docs\LITERATURE_REVIEW_MATRIX.md](D:\ANN for Early Neurological Detection\dat-spect-parkinsonian-screening\docs\LITERATURE_REVIEW_MATRIX.md): paper-level overlap analysis and surviving gap
- [D:\ANN for Early Neurological Detection\dat-spect-parkinsonian-screening\docs\USP_COMPARISON.md](D:\ANN for Early Neurological Detection\dat-spect-parkinsonian-screening\docs\USP_COMPARISON.md): direct USP comparison and refined USP V3
- [D:\ANN for Early Neurological Detection\dat-spect-parkinsonian-screening\docs\IDEA_VALIDATION.md](D:\ANN for Early Neurological Detection\dat-spect-parkinsonian-screening\docs\IDEA_VALIDATION.md): feasibility and scope control
- [D:\ANN for Early Neurological Detection\dat-spect-parkinsonian-screening\docs\TECHNICAL_ARCHITECTURE.md](D:\ANN for Early Neurological Detection\dat-spect-parkinsonian-screening\docs\TECHNICAL_ARCHITECTURE.md): end-to-end data and model flow
- [D:\ANN for Early Neurological Detection\dat-spect-parkinsonian-screening\docs\EXPERIMENT_PLAN.md](D:\ANN for Early Neurological Detection\dat-spect-parkinsonian-screening\docs\EXPERIMENT_PLAN.md): baselines, ablations, and evaluation
- [D:\ANN for Early Neurological Detection\dat-spect-parkinsonian-screening\docs\RISK_REGISTER.md](D:\ANN for Early Neurological Detection\dat-spect-parkinsonian-screening\docs\RISK_REGISTER.md): technical, data, and reviewer-facing risks
- [D:\ANN for Early Neurological Detection\dat-spect-parkinsonian-screening\docs\PUBLICATION_STRATEGY.md](D:\ANN for Early Neurological Detection\dat-spect-parkinsonian-screening\docs\PUBLICATION_STRATEGY.md): venue strategy and claim discipline
- [D:\ANN for Early Neurological Detection\dat-spect-parkinsonian-screening\docs\REFERENCES_TABLES.md](D:\ANN for Early Neurological Detection\dat-spect-parkinsonian-screening\docs\REFERENCES_TABLES.md): compact dataset and paper reference tables

## Current Limitations

- No approved PPMI data files are currently stored under `data/raw/`.
- No experimental results are claimed anywhere in this repository.
- Exact PPMI field names and visit-level completeness remain unverified until the real download is audited.
- Severity modeling is a conditional objective, not a guaranteed one.
- Any future publication claim must remain conservative unless the audited data truly support it.
