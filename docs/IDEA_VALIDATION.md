# Idea Validation

## Problem Statement

Early Parkinsonian syndromes are clinically important and often diagnostically uncertain, but many current AI studies on Parkinson's disease either ignore DaT SPECT altogether or use it only for narrow classification tasks without an interpretable, clinically disciplined workflow.

The practical challenge is not only to classify an image. It is to produce a result that a clinician or reviewer can trace back to striatal signal, asymmetry, and reliability limits.

## Clinical Motivation

DaT SPECT is already part of the diagnostic ecosystem for assessing nigrostriatal dopaminergic deficit, especially when the clinical picture is uncertain. A useful research pipeline should therefore support the actual clinical reading logic rather than replace it with a black-box score.

That makes bilateral caudate and putamen signal, asymmetry, and uncertainty especially relevant:

- striatal reduction is the core imaging phenomenon
- left-right imbalance is clinically meaningful, especially early in disease
- some cases are genuinely borderline or inconclusive
- a screening-support output is more credible if it exposes its confidence and regional basis

## Technical Motivation

The literature already shows that DaT SPECT classification is possible. What remains more defensible is a pipeline that is:

- reproducible across table-based and image-based data entry points
- explicit about bilateral regional information
- calibrated rather than overconfident
- cautious about severity claims unless the labels are truly present and aligned

This is technically stronger than a generic "we trained a CNN on DaTSCAN" paper because it ties the model to measurable imaging structure and auditable outputs.

## Why DaT SPECT

DaT SPECT is the right modality for this project because the target question is not generic Parkinson prediction from any signal. It is Parkinsonian pattern screening from dopaminergic imaging.

Relative strengths for this paper:

- closer to the clinical screening use case than voice or gait datasets
- directly linked to striatal dopamine transporter loss
- compatible with semiquantitative features such as SBR-style regional uptake
- already represented in the literature and reviewer vocabulary for PD-related imaging support

## Why ROI Weighting

Region weighting is valuable only if it is anchored in known anatomy and measurable bilateral uptake rather than decorative attention maps.

The most defensible route is:

- start from bilateral striatal regions or derived bilateral striatal values
- make model dependence on left/right caudate and putamen explicit
- verify that the model is not exploiting irrelevant global artifacts

That is more clinically legible than a whole-image score with no regional traceability.

## Why Hemispheric Asymmetry

Asymmetry is one of the strongest ideas in the current project because it is both clinically intuitive and literature-supported. Parkinsonian motor and dopaminergic changes are often asymmetric, particularly early in the disease course.

Asymmetry adds value because it:

- converts bilateral values into an interpretable derived signal
- can be audited directly
- supports ablation experiments
- is not merely a post hoc explanation artifact

It also helps separate the project from generic image classification work.

## Why Uncertainty Estimation

Uncertainty is not optional if the project wants to use screening-support language responsibly.

Two reasons matter:

1. DaT SPECT interpretation includes borderline and inconclusive cases in real practice.
2. Recent DAT-SPECT literature already shows that raw classifier outputs can be overconfident, and that uncertainty detection is clinically relevant.

Therefore, a credible pipeline should report:

- calibrated probabilities or confidence
- uncertainty thresholds
- failure or triage behavior for low-certainty cases

This is one of the few parts of the project that still has clear reviewer-facing value if done rigorously.

## Why Severity Estimation

Severity estimation is potentially valuable but should not be oversold.

Why it matters:

- it connects imaging analysis to clinical status rather than only binary categorization
- it allows a secondary question about whether imaging-derived regional signal is linked to motor burden
- it can strengthen the paper if the labels are complete and visit-matched

Why it is risky:

- imaging does not necessarily map tightly to a single severity scale
- missingness and timing mismatch can be severe
- reviewers will question the endpoint if labels are sparse or weakly aligned with imaging visits

Severity should therefore remain secondary until the PPMI audit proves otherwise.

## What Is Feasible With Public or Request-Access Data

### Feasible now

- literature-backed documentation
- dataset selection and access planning
- a table-first technical architecture
- open-backup planning with NTUA
- a feature design centered on bilateral uptake and asymmetry

### Feasible after PPMI access

- diagnosis-linked classification
- subject-wise split design
- asymmetry feature modeling
- uncertainty calibration evaluation
- severity modeling if MDS-UPDRS coverage is adequate

### Not yet feasible

- any experimental result claim
- any verified PPMI schema statement beyond the official guidance documents
- any raw-image explainability promise that assumes local image access

## What Is Risky

- building the story around ANN novelty instead of imaging logic
- promising raw-image ROI extraction before verifying image access and preprocessing reproducibility
- keeping severity as a mandatory contribution before label completeness is known
- treating open backup datasets as equivalent to PPMI
- implying diagnosis rather than screening support

## What Must Be Removed If Labels Are Unavailable

If the audited dataset lacks reliable severity labels or visit alignment, the following should be removed or downgraded:

- MDS-UPDRS-linked severity estimation as a primary contribution
- claims about disease staging
- any conclusion that imaging-derived features predict longitudinal severity robustly

The reduced but still defensible paper would then focus on:

- Parkinsonian pattern classification
- bilateral ROI/striatal features
- asymmetry quantification
- calibrated uncertainty
- conservative explanation output

## Final Project Direction

The idea is feasible, but only in a narrowed form.

The strongest direction is not "do everything at once." It is:

1. use PPMI as the main target dataset
2. enter through derived DaTscan analysis tables if possible
3. make bilateral striatal signal and asymmetry explicit
4. treat calibrated uncertainty as a core contribution
5. keep severity as a secondary endpoint
6. keep raw-image explainability as an extension, not a promise

That version is still ambitious, but it is substantially more defensible than the original unfiltered USP wording.
