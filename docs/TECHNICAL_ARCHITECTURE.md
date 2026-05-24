# Technical Architecture

## Purpose

Define the end-to-end research pipeline for a reproducible DaT SPECT screening-support study without assuming that raw images or PPMI tables are already present locally.

## Pipeline Overview

DaT SPECT input  
-> dataset audit  
-> image quality control  
-> preprocessing  
-> ROI extraction  
-> striatal feature extraction  
-> hemispheric asymmetry calculation  
-> region-aware classifier  
-> uncertainty calibration  
-> severity estimation  
-> explainability output  
-> clinical-style report

## Stage-by-Stage Architecture

| Stage | Input | Output | Method | Library | Validation | Risk |
|---|---|---|---|---|---|---|
| Dataset audit | Raw exports or image metadata plus clinical tables | Verified cohort manifest and field map | Schema inspection, join-key audit, missingness report | `pandas`, `pathlib` | Required fields present; participant/visit logic reviewed | Wrong joins or mislabeled cohorts |
| Image quality control | Raw DaT SPECT images or metadata | Excluded/flagged low-quality scans and QC log | Scanner/protocol checks, missing slice checks, basic dimension sanity checks | `pandas`, `nibabel`, `SimpleITK` if images exist | QC log reviewed before modeling | Site variability and silent image corruption |
| Preprocessing | Raw images or derived tables | Standardized image space or cleaned analysis table | Intensity normalization, registration-derived features, or table cleaning | `numpy`, `SimpleITK`, `nibabel`, `pandas` | Deterministic preprocessing record | Hidden scanner/protocol confounding |
| ROI extraction | Raw images in usable form | Bilateral caudate/putamen/striatal signal | Atlas-based or template-based ROI extraction; skipped if derived ROI tables already exist | `SimpleITK`, `nibabel`, optional MONAI | Visual spot checks or consistency with official derived outputs | Misregistration and unreliable automated ROIs |
| Striatal feature extraction | ROI masks or derived analysis tables | Bilateral regional uptake feature table | SBR or uptake summary extraction, region aggregation | `numpy`, `pandas` | Distribution checks by cohort and visit | Feature mismatch across sources |
| Hemispheric asymmetry calculation | Bilateral regional features | Asymmetry indices per region | Absolute and optionally signed asymmetry formulas | `numpy`, `pandas` | Zero-division and missingness checks | Unstable features if bilateral inputs are noisy |
| Region-aware classifier | ROI feature table | Parkinsonian pattern probabilities and labels | Classical baseline plus tabular neural model with explicit regional inputs | `scikit-learn`, `PyTorch` | Subject-wise CV, held-out metrics, ablation | Overfitting and data leakage |
| Uncertainty calibration | Raw classifier outputs | Calibrated confidence and uncertainty flags | Temperature scaling, entropy, calibration curves | `scikit-learn`, `numpy` | ECE, Brier score, reliability plots | Overconfident probabilities |
| Severity estimation | ROI features plus verified clinical targets | Continuous or grouped severity output | Secondary regression or ordinal classification | `scikit-learn`, `PyTorch` | MAE, RMSE, rank correlation, class balance review | Weak label alignment or missingness |
| Explainability output | Model predictions and regional features | Region-linked explanation summary | SHAP for tabular models; Grad-CAM only if raw-image CNN path is active | `shap`, `captum` or similar if needed | Stability and clinical plausibility review | Attractive but misleading explanations |
| Clinical-style report | Prediction, uncertainty, asymmetry, severity status | Structured per-subject report object | Schema-based reporting and serialization | `pydantic` or plain dataclasses | Field completeness checks | Overstating unsupported findings |

## Data Flow

### Preferred data flow

1. Load participant-level clinical exports and DaTscan-derived analysis tables.
2. Reconcile participant and visit keys.
3. Create a subject-visit cohort manifest.
4. Build a bilateral striatal feature table.
5. Derive asymmetry indices.
6. Split by subject.
7. Train and evaluate classification first.
8. Add calibration.
9. Add severity only on the audited severity-ready subset.

### Raw-image extension flow

If PPMI raw images become available and reproducible preprocessing is established:

1. Load image metadata and raw image files.
2. Run QC.
3. Register or align images to a chosen template strategy.
4. Extract bilateral striatal regions.
5. Compare extracted values against any available derived analysis tables.
6. Decide whether raw-image modeling adds enough value to justify the complexity.

## Model Flow

### Baseline model path

- Logistic regression
- Random forest
- Optional SVM

Purpose:

- establish whether bilateral ROI and asymmetry features already carry strong signal
- provide interpretable baselines
- check whether a neural model is actually necessary

### Region-aware neural path

- input nodes grouped by left/right caudate and putamen features
- optional asymmetry features added explicitly, not hidden inside the network
- calibration performed after model training rather than assumed from logits

This is a safer story than presenting ANN as the novelty by itself.

## Feature Flow

### Core features

- left caudate uptake or SBR
- right caudate uptake or SBR
- left putamen uptake or SBR
- right putamen uptake or SBR

### Derived features

- caudate asymmetry index
- putamen asymmetry index
- optional striatal asymmetry summaries
- optional visit-normalized changes for longitudinal subsets

### Optional supporting features

- age
- sex
- baseline clinical variables if they are justified and leakage-safe

Clinical variables should not be added casually. They must be documented and audited for timing and leakage.

## Explainability Flow

The project should prefer explanation methods that match the active model type.

### If the main model is tabular

- use SHAP or similarly transparent feature-attribution methods
- report regional contributions at the left/right caudate and putamen level
- tie explanation language to measurable feature changes rather than heatmap aesthetics

### If a raw-image CNN extension is activated

- use Grad-CAM or a closely related saliency approach
- validate whether highlighted regions are actually striatal
- treat these maps as supportive evidence, not proof of mechanistic insight

## Severity Estimation Flow

Severity modeling must be gated by the data audit.

1. Confirm available severity scales and visit alignment.
2. Choose one primary target:
   - continuous MDS-UPDRS motor score, or
   - predeclared severity bands if clinically justified
3. Keep severity modeling on a subset that has explicit label completeness.
4. Report it as a secondary analysis unless data support is unusually strong.

## Uncertainty Flow

Uncertainty is central to the architecture because DaT SPECT screening can include borderline or inconclusive cases.

The workflow should include:

1. raw model score generation
2. post hoc calibration or uncertainty modeling
3. uncertainty thresholding
4. reporting logic that can mark a case as low confidence rather than forcing a hard conclusion

Minimum uncertainty outputs:

- calibrated confidence
- entropy or comparable uncertainty measure
- uncertainty flag suitable for triage or manual review

## Failure Modes

| Failure Mode | Likely Cause | Consequence | Mitigation |
|---|---|---|---|
| Imaging and clinical rows do not align | wrong participant/visit joins | invalid cohort | audit joins before modeling |
| Raw-image ROI extraction is unstable | scanner variability or registration error | noisy or biased regional features | start from derived tables first |
| Severity subset becomes too small | missing visit-matched labels | weak secondary analysis | downgrade severity to exploratory or remove it |
| Good classification but poor calibration | overconfident model | unsafe screening-support output | perform explicit calibration and report ECE/Brier |
| Explanation highlights irrelevant regions | post hoc method instability | reviewer distrust | prefer tabular explanations first and validate saliency |
| Visit leakage | row-wise rather than subject-wise split | inflated metrics | split by subject and preserve visit grouping |
| Site effects dominate signal | multicenter protocol differences | poor generalization | document source, use robust validation, examine calibration by source if possible |

## Current Architectural Decision

The safest architecture for this project is a **table-first, region-aware pipeline** that can accept raw images later, rather than a raw-image-only design from day one.

That choice preserves scientific rigor, reduces access-related blockage, and keeps the claimed contribution aligned with what the currently verified dataset landscape can realistically support.

## Dataset Adapter Design

The project now uses a dataset-adapter pattern so backup development work can proceed without confusing NTUA with PPMI.

### NTUA Adapter Now

Implemented components:

- `src/data_loading/load_ntua.py`
- `src/preprocessing/image_manifest.py`
- `src/preprocessing/image_preprocess.py`
- `src/features/image_features.py`
- `src/features/basic_asymmetry.py`
- `src/models/image_baselines.py`
- `src/evaluation/evaluate_classification.py`
- `scripts/audit_ntua_dataset.py`
- `scripts/build_ntua_manifest.py`
- `scripts/run_ntua_baseline.py`

NTUA adapter flow:

```text
local NTUA folder
-> image manifest
-> subject-wise split
-> DaT-only image filter
-> simple grayscale preprocessing
-> handcrafted image features
-> classical baseline models
-> held-out subject-wise evaluation
-> calibration summaries
```

This adapter is deliberately approximate. The half-image asymmetry feature is an engineering proxy for development only. It must not be described as striatal ROI asymmetry.

### PPMI Adapter Later

The PPMI adapter should not reuse NTUA assumptions blindly. It should be built around actual PPMI exports after access approval:

```text
PPMI clinical and DaTscan exports
-> participant/visit audit
-> derived DaTscan/SBR table loader or raw-image loader
-> bilateral striatal feature contract
-> PPMI-specific subject-wise and visit-aware splits
-> severity-ready subset construction
```

The common interface should eventually expose:

- manifest dataframe
- subject-level summary
- split groups
- diagnosis target
- modality-specific feature source
- metadata availability

The adapter boundary lets NTUA help us test ingestion and leakage controls now, while preserving PPMI as the final target for the full USP.

## Configured Baseline Runner

Phase 3 adds a config-driven NTUA runner:

```text
scripts/run_ntua_configured_baseline.py
```

Input config:

```text
experiments/configs/ntua_backup_baseline.yaml
```

The runner performs:

- manifest loading
- DaT-only filtering
- subject-wise train/validation/test split
- handcrafted image feature extraction
- balanced logistic regression and random forest baselines
- image-level prediction export
- subject-level mean-probability aggregation
- validation-only threshold selection
- held-out test evaluation
- calibration reporting

## Subject-Level Prediction Aggregation

Image-level predictions are aggregated by subject before the clinically relevant threshold comparison. Each subject receives:

- one true label
- mean PD probability across DaT images
- default prediction at threshold `0.5`
- validation-selected-threshold prediction
- image count

The aggregation code raises an error if a subject has conflicting true labels.

## Validation-Threshold Selection

Threshold selection is performed only on validation subject-level predictions. The selected threshold is then applied to the held-out test set.

This prevents the test set from silently becoming part of model tuning and makes specificity behavior visible. In the current NTUA run, threshold tuning improved validation behavior but did not solve held-out test specificity for the random forest baseline.

## Calibration Report Output

The configured runner writes:

```text
experiments/results/ntua_calibration_report.json
```

The report includes:

- Brier score
- expected calibration error
- confidence summary
- calibration bins

These calibration outputs are reliability diagnostics only. They are not clinical confidence validation.
