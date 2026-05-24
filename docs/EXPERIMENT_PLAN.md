# Experiment Plan

## Purpose

Define a publication-oriented experimental program that can start from audited DaT SPECT tables, scale to region-aware modeling, and stop safely if severity labels or raw images are insufficient.

## Preconditions

No experiment should be run until the following are confirmed:

1. diagnosis labels are verified from real data
2. participant and visit identifiers are reconciled
3. bilateral caudate and putamen values or equivalent raw-image extraction route is verified
4. subject-wise split logic is implemented
5. the cohort manifest records which rows are eligible for classification and which rows are eligible for severity analysis

## Baseline Experiments

### Experiment 1: Classical ML using ROI features

Goal:

- establish a leakage-safe baseline from bilateral striatal features

Candidate models:

- logistic regression
- random forest
- optional SVM

Inputs:

- left/right caudate
- left/right putamen
- optionally age and sex only if justified and leakage-safe

Expected value:

- tells us whether classical models already capture most of the signal

### Experiment 2: ANN using ROI features

Goal:

- test whether a compact neural model adds value over classical tabular baselines

Inputs:

- same bilateral ROI features as Experiment 1

Expected value:

- determines whether ANN deserves to stay in the final paper framing

### Experiment 3: Region-aware ANN

Goal:

- structure the neural input around left/right striatal regions rather than unstructured feature concatenation

Inputs:

- bilateral caudate and putamen features
- optional grouped or weighted regional blocks

Expected value:

- improves the alignment between model structure and anatomy

### Experiment 4: ANN with asymmetry features

Goal:

- test whether explicit asymmetry adds information beyond bilateral raw regional values

Inputs:

- Experiment 3 features plus asymmetry indices

Expected value:

- determines whether asymmetry is merely descriptive or materially useful for prediction

### Experiment 5: ANN or best baseline with uncertainty calibration

Goal:

- convert raw prediction scores into calibrated screening-support outputs

Methods:

- temperature scaling
- entropy-based uncertainty
- optional dropout-based uncertainty only if the model family supports it cleanly

Expected value:

- provides the most clinically defensible addition beyond accuracy

### Experiment 6: Severity estimation model if severity labels exist

Goal:

- test whether imaging-derived regional features are associated with or predictive of severity-linked endpoints

Possible targets:

- continuous MDS-UPDRS motor-linked score
- predeclared severity band if justified

Expected value:

- secondary endpoint only

### Experiment 7: Fallback binary classification-only model if severity labels are missing

Goal:

- keep the paper publishable even if severity is not usable

Outputs:

- classification result
- asymmetry report
- calibrated uncertainty
- explanation summary

Expected value:

- preserves a coherent paper with lower risk

## Classification Metrics

- Accuracy
- Sensitivity
- Specificity
- Precision
- Recall
- F1 score
- ROC AUC

These should be reported with cohort and split details, not as standalone numbers.

## Uncertainty Metrics

- Expected calibration error
- Brier score
- Reliability curve
- Confidence distribution
- Accuracy within low-, medium-, and high-confidence bins

The project should also record the behavior of a low-confidence rejection rule if one is used.

## Severity Metrics

- MAE
- RMSE
- Spearman correlation
- Ordinal classification metrics if severity is modeled as bands

Severity results should always state the usable sample size after label-completeness filtering.

## Leakage Controls

- Split by subject, never by row alone.
- Keep repeated visits from the same participant inside the same split unless the experiment is explicitly longitudinal and leakage-safe.
- Do not compute normalization or calibration parameters on the test fold.
- Record whether any clinical covariates are baseline-only, visit-matched, or outcome-derived.

## Ablation Matrix

| Experiment | Features | Model | Purpose | Required Data | Risk |
|---|---|---|---|---|---|
| E1 | Bilateral caudate/putamen features | Logistic regression / RF / SVM | Establish strong classical baseline | Verified ROI or SBR values | May already saturate performance, making ANN contribution weak |
| E2 | Same as E1 | Compact ANN | Test whether neural model adds value | Same as E1 | Overfitting on small cohorts |
| E3 | Bilateral ROI grouped by anatomy | Region-aware ANN | Align model structure with anatomy | Same as E1 | Benefit may be small if feature count is tiny |
| E4 | E3 plus asymmetry indices | Region-aware ANN | Test explicit asymmetry contribution | Verified bilateral values | Asymmetry may be redundant with raw bilateral values |
| E5 | Best classifier output scores | Calibration layer | Convert raw scores to screening-support confidence | Held-out predictions | Good accuracy but poor calibration |
| E6 | ROI plus asymmetry plus verified severity target | Regression or ordinal model | Secondary severity endpoint | Visit-matched MDS-UPDRS or equivalent | Missingness and weak label alignment |
| E7 | ROI plus asymmetry plus uncertainty only | Best feasible classification path | Fallback publishable scope | Classification-ready subset | Reduced novelty if severity is absent |

## Experiment Execution Order

1. Audit the dataset.
2. Build the classification-ready cohort.
3. Run E1 before any neural modeling.
4. Run E2 and E3 only if the sample size supports them.
5. Run E4 to determine whether asymmetry earns a place in the final model.
6. Run E5 on the best classifier from E1-E4.
7. Run E6 only on the severity-ready subset.
8. If E6 is underpowered, fall back to E7 and remove severity from the main claim.

## Decision Rules

### Keep asymmetry in the main paper if

- it improves discrimination materially, or
- it produces stable clinically meaningful explanation/reporting value even when metric gains are modest

### Keep ANN in the main paper if

- it beats or matches classical models while preserving interpretability and calibration

### Keep severity in the main paper if

- label completeness is adequate
- visit matching is clean
- results remain stable under subject-wise validation

### Remove severity from the main paper if

- usable sample size collapses after audit
- labels are poorly aligned with imaging visits
- effect estimates are unstable across folds

## Deliverables Per Experiment

Each experiment must save:

- cohort definition
- feature list
- split specification
- preprocessing choices
- model configuration
- metric outputs
- calibration artifacts if applicable
- notes on assumptions and exclusions

## Current Recommendation

The experiments should begin with a **table-first bilateral ROI pipeline**. Raw-image modeling is an extension, not the opening move.

## NTUA Backup Experiment Track

NTUA is now used as a temporary open development dataset while PPMI access is pending. This track is intentionally reduced and should not be merged with the final PPMI experiment claims.

### NTUA Track Scope

Supported now:

- dataset audit
- subject-level manifest creation
- PD vs non-PD classification
- DaT PNG ingestion
- subject-wise splitting
- handcrafted image features
- simple logistic regression and random forest baselines
- basic calibration and uncertainty summaries from model probabilities

Deferred until PPMI:

- MDS-UPDRS severity modeling
- PPMI-derived SBR or DaTscan analysis tables
- clinically grounded striatal ROI extraction
- publication-grade severity interpretation

### NTUA Commands

```powershell
python scripts/audit_ntua_dataset.py
python scripts/build_ntua_manifest.py
python scripts/run_ntua_baseline.py
```

If the default Python environment cannot install `scikit-learn`, use a Python 3.12 environment. The local verification run used:

```powershell
& 'C:\Users\Pushakar\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe' -B scripts\run_ntua_baseline.py
```

### NTUA Baseline Outputs

- `data/processed/ntua_manifest.csv`
- `experiments/results/ntua_feature_table.csv`
- `experiments/results/ntua_baseline_predictions.csv`
- `experiments/results/ntua_baseline_metrics.json`

### NTUA Limitation

The NTUA baseline is a pipeline test and a backup experiment. It should be reported internally as "open backup dataset development evidence," not as final proof of the research USP. The subject count is small, the extracted local MRI set is incomplete relative to the README, and the image-half asymmetry feature is only approximate image-level asymmetry, not clinical striatal ROI asymmetry.

## Phase 3 Status: Reliable NTUA Baseline

Phase 3 upgrades the NTUA track from a simple script run into a config-driven reliability experiment.

Config:

```text
experiments/configs/ntua_backup_baseline.yaml
```

Runner:

```text
scripts/run_ntua_configured_baseline.py
```

### Phase 3 Rules

- Split by subject only.
- Filter to DaT images before baseline training.
- Use balanced class weights for logistic regression and random forest.
- Select thresholds on validation subject-level predictions only.
- Apply the selected threshold to held-out test subjects after selection.
- Report specificity, balanced accuracy, Brier score, expected calibration error, and confusion matrix counts.
- Do not use NTUA outputs as final clinical validation.

### Phase 3 Outputs

- `experiments/results/ntua_baseline_predictions.csv`
- `experiments/results/ntua_subject_predictions.csv`
- `experiments/results/ntua_model_comparison.csv`
- `experiments/results/ntua_threshold_analysis.csv`
- `experiments/results/ntua_calibration_report.json`
- `experiments/results/ntua_baseline_metrics.json`

### Specificity Issue Tracking

The previous random forest baseline collapsed toward PD prediction and produced subject-level specificity `0.0`. Phase 3 now makes that behavior measurable through threshold analysis.

The validation-selected thresholds were:

| Model | Validation-selected threshold | Validation subject balanced accuracy | Validation subject specificity |
|---|---:|---:|---:|
| Logistic regression | 0.45 | 0.597 | 0.75 |
| Random forest | 0.40 | 0.75 | 0.50 |

Held-out test behavior remains weak:

| Model | Test level | Threshold | Accuracy | Balanced accuracy | Sensitivity | Specificity |
|---|---|---:|---:|---:|---:|---:|
| Logistic regression | Subject default | 0.50 | 0.429 | 0.450 | 0.400 | 0.500 |
| Logistic regression | Subject validation-selected | 0.45 | 0.286 | 0.200 | 0.400 | 0.000 |
| Random forest | Subject default | 0.50 | 0.571 | 0.400 | 0.800 | 0.000 |
| Random forest | Subject validation-selected | 0.40 | 0.571 | 0.400 | 0.800 | 0.000 |

Interpretation:

The threshold mechanism is working, but the NTUA handcrafted-feature baseline does not yet generalize well on held-out subjects. This should be documented as a limitation, not optimized away.
