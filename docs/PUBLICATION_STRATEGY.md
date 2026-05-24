# Publication Strategy

## Purpose

Position the project for a venue that values medical imaging rigor, conservative clinical framing, and reproducible methodology rather than only high classification numbers.

## Publication Framing

The paper should be positioned as:

- a DaT SPECT screening-support study
- an interpretable and uncertainty-aware medical imaging analysis pipeline
- a reproducible feature- and region-linked methodology

It should **not** be positioned as:

- definitive diagnosis
- a raw deep learning accuracy contest
- the first-ever use of ANN or CNN on DaT SPECT

## Venue Comparison

| Venue | Fit | Route | APC | Indexing | Difficulty | Why Suitable | Risk |
|---|---|---|---|---|---|---|---|
| npj Parkinson's Disease | High | Stretch target if PPMI-based study is strong, calibrated, and clinically disciplined | US$4090 (official APC page) | NLM Catalog listed | High | Parkinson-specific audience, open access, disease-focused readership | Novelty bar is high and reviewers will expect strong cohort and claim discipline |
| Parkinsonism & Related Disorders | High | Primary disease-focused route if results are clinically useful and writing is conservative | Needs verification | NLM Catalog listed | High | Strong movement-disorders audience and direct relevance to clinically uncertain parkinsonism | May be less receptive if the paper reads as generic AI without strong clinical grounding |
| Clinical Parkinsonism & Related Disorders | Medium to high | Practical fallback for a careful clinically framed screening-support study | Needs verification | Needs verification | Medium | Good thematic fit for pragmatic clinical AI support work | Lower methods prestige; may still require strong real-world framing |
| EJNMMI Research | Medium to high | Good if the paper emphasizes imaging methodology, quantification, calibration, and translational relevance | Needs verification | Needs verification | High | Nuclear medicine audience is appropriate for DaT SPECT work | Reviewers may expect stronger imaging protocol detail and external robustness analysis |
| EJNMMI Physics | Medium | Good if the paper becomes more about semiquantification, ROI engineering, and imaging-method comparison | Needs verification | Needs verification | Medium | Strong fit for technical imaging validation and quantification logic | Less ideal if the final manuscript becomes primarily a clinical prediction paper |
| Computers in Biology and Medicine | Medium | Methods-driven fallback if the work remains technically strong but less disease-journal ready | USD 3080 (journal page snippet) | Needs verification | Medium | Accepts medical AI and translational computational studies | Can dilute the Parkinson-specific clinical audience |

## Route Selection Logic

### Best-case route

Choose a Parkinson-specific venue if the final study includes:

- a strong PPMI cohort
- clear subject-wise validation
- calibrated uncertainty
- conservative clinical claims
- at least one result that is more informative than raw accuracy

### Methods-first fallback route

Choose an imaging or computational medicine venue if:

- the final contribution is mainly feature engineering, ROI/asymmetry design, or calibration methodology
- severity is dropped
- the paper is stronger as a technical pipeline than as a disease-specific clinical study

## Minimum Submission Standard

Before submission, the study should contain:

1. a documented dataset audit
2. explicit leakage control
3. comparison against classical baselines
4. asymmetry ablation
5. calibration evaluation
6. clear statement on whether severity is primary, secondary, or removed
7. clinically conservative interpretation language

## Claims to Avoid

- first ever ANN on DaT SPECT
- replacement for nuclear medicine interpretation
- definitive Parkinson's diagnosis
- strong severity prediction claims without label-completeness evidence

## Strongest Claim Direction

The strongest likely claim is:

`A region-aware and uncertainty-calibrated DaT SPECT screening-support pipeline that makes bilateral striatal signal and asymmetry explicit, with severity modeling evaluated only where data completeness allows it.`

## Recommended Manuscript Order

1. Dataset and cohort audit
2. Bilateral ROI and asymmetry feature design
3. Baseline versus region-aware model comparison
4. Calibration and uncertainty utility
5. Severity secondary analysis if supported
6. Clinical interpretation and limitations

## Current Recommendation

Do not choose the target venue finally until the PPMI audit is complete. The audit will determine whether the paper is best framed as:

- a Parkinson-specific screening-support study, or
- a more technical imaging-analysis study with a narrower clinical claim
