# USP Comparison

## Purpose

Compare the two candidate research framings against the actual dataset landscape and current DaT SPECT literature, then select a version that can survive reviewer scrutiny.

## Head-to-Head Comparison

| Criterion | USP 1 | USP 2 | Winner |
|---|---|---|---|
| Dataset feasibility | More forgiving because it can be implemented with derived tables and without full raw-image ROI extraction | More demanding because it assumes reliable ROI engineering, asymmetry, uncertainty, and severity together | USP 1 |
| Novelty | Moderate. Integrated workflow language overlaps with existing explainable CNN papers | Higher on paper because it names asymmetry and uncertainty explicitly | USP 2 |
| Implementation complexity | Lower | Higher | USP 1 |
| Clinical interpretability | Good if explanations are region-linked and outputs are conservative | Very good if bilateral striatal features and asymmetry are explicit | USP 2 |
| Publication strength | Decent but at risk of sounding generic | Stronger if the scope is narrowed and executed cleanly | USP 2 |
| Risk of being too broad | High because "classification + explainability + severity" is easy to say and hard to prove | High if raw ROI extraction and severity are both treated as mandatory | Tie |
| Risk of being incremental | High because many papers already combine classification and explanation | Lower than USP 1, but only if uncertainty and asymmetry are central rather than decorative | USP 2 |
| Required labels | Diagnosis labels plus any severity labels if severity is claimed | Diagnosis labels, bilateral ROI signal, and preferably severity labels | USP 1 |
| Dependency on ROI extraction | Medium. Can fall back to ROI-derived tables | High if phrased as automated ROI extraction from raw images | USP 1 |
| Dependency on severity labels | Medium | High if severity remains part of the main claim | USP 1 |
| Reviewer rejection risk | High for being broad and insufficiently specific | Medium if narrowed; high if left unchanged | USP 2, but only after narrowing |

## USP 1 Technical Decomposition

### Input

- DaT SPECT images or derived DaTscan feature tables
- diagnosis-linked participant records
- optional severity-linked clinical tables

### Output

- Parkinsonian pattern classification
- explanation output
- severity-linked interpretation

### Required dataset labels

- diagnosis target
- participant and visit identifiers
- severity labels if severity remains in scope

### Required preprocessing

- subject/visit reconciliation
- missingness audit
- basic imaging or derived-feature standardization

### Required model blocks

- classification model
- explanation layer
- optional severity model

### Required evaluation

- classification metrics
- explanation plausibility checks
- severity metrics if severity is retained

### Main weakness

USP 1 is easy to understand but too close to the "integrated explainable ML pipeline" pattern that already exists in the literature. On its own, it does not clearly identify a technical feature that reviewers will remember.

## USP 2 Technical Decomposition

### Input

- DaT SPECT images or bilateral striatal uptake tables
- diagnosis-linked participant records
- visit-matched clinical severity records if available

### Output

- Parkinsonian pattern classification
- bilateral ROI contribution profile
- hemispheric asymmetry metrics
- calibrated uncertainty score
- optional severity estimate

### Required dataset labels

- diagnosis target
- left/right caudate and putamen signal or raw images from which they can be derived
- visit identifiers
- severity labels if severity remains in the core claim

### Required preprocessing

- subject-level and visit-level alignment
- ROI extraction or ROI-table verification
- asymmetry feature derivation
- train/validation/test logic that avoids patient leakage

### Required model blocks

- region-aware classifier
- asymmetry feature module
- calibration module
- optional severity head or secondary model

### Required evaluation

- classification metrics
- calibration metrics
- ablation of bilateral ROI versus ROI+asymmetry
- severity validation if labels are complete

### Main weakness

USP 2 becomes fragile if the project insists on all of the following at once: automated ROI extraction from raw images, ANN as the central novelty, calibrated uncertainty, and severity estimation. The current data landscape supports a narrower version more convincingly than the full original wording.

## Existing Overlap

The current literature already covers large parts of both candidate USPs:

- **SBR and ROI-feature classification**: Prashanth et al. 2014 and Taylor & Fenner 2017
- **shape and image-feature classification**: Kalatzis et al. 2017 and related classification papers
- **ANN and prognosis from DaTscan features**: Tang et al. 2019
- **CNN-based raw-image classification**: 2019 arXiv classification work and later ensemble CNN papers
- **explainability**: the LIME paper and the LRP-based clinically uncertain parkinsonism paper
- **severity or progression linkage**: Tang et al. 2019, Adams et al. 2021, Zhou et al. 2021, and multimodal progression papers
- **asymmetry as a dedicated signal**: Jeong et al. 2022
- **uncertainty or inconclusive-case handling**: Buchert and colleagues' 2024 work

So the project cannot safely claim novelty in classification, explainability, severity, or ANN usage taken separately.

## Likely Reviewer Objections

1. "This looks like a bundle of existing ideas rather than one focused contribution."
2. "Why is ANN the centerpiece when the key signal seems to come from bilateral SBR/ROI features?"
3. "Severity estimation sounds underpowered unless visit-matched MDS-UPDRS coverage is demonstrated."
4. "Raw-image ROI extraction is not convincing unless the preprocessing pipeline is fully standardized and reproducible."
5. "Uncertainty must be quantified, not merely reported."
6. "How is this meaningfully different from existing explainable DAT-SPECT CNN papers?"

## Final Recommendation

**C. Merge both**

The merged route is stronger than either original wording alone, but it must be narrowed. The merged version should:

- keep the integrated workflow framing from USP 1
- keep the measurable striatal/asymmetry/uncertainty logic from USP 2
- avoid forcing raw-image ROI extraction into the main claim
- avoid forcing severity into the main claim before the PPMI audit proves the labels are usable
- avoid overclaiming ANN novelty

## Final Refined USP V3

**This work proposes a region-aware, interpretable DaT SPECT screening-support pipeline that uses bilateral striatal uptake features and explicit hemispheric asymmetry indices for Parkinsonian pattern classification, reports calibrated predictive uncertainty for case triage, and evaluates MDS-UPDRS-linked severity modeling as a secondary endpoint when visit-matched labels are sufficiently complete.**

## What This Means in Practice

- The **core deliverable** is not "an ANN paper." It is a reproducible, clinically legible DaT SPECT screening workflow.
- The **core technical contribution** is not raw deep classification alone. It is the combination of bilateral striatal feature use, explicit asymmetry, and calibrated uncertainty.
- The **severity component** is valuable, but only if the data audit supports it.
- The **explainability component** should be ROI-linked and honest about what comes from model structure versus post hoc interpretation.
