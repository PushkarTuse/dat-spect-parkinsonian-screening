# Risk Register

## Purpose

Track the real risks that could block, weaken, or invalidate the project before implementation accelerates.

| Risk | Severity | Why it matters | Mitigation |
|---|---|---|---|
| Dataset access blocked | High | PPMI is the only strong primary dataset for the full paper concept | Apply through the official route immediately; keep NTUA as an open backup for ingestion and limited fallback work |
| Severity labels unavailable or poorly aligned | High | Severity is a major part of the original USP, but it depends on visit-matched clinical measures | Treat severity as secondary until the audit proves label completeness |
| ROI extraction unreliable | High | Bad regional values would undermine classification, asymmetry, and explanation simultaneously | Prefer PPMI-derived analysis tables first; validate any raw-image ROI extraction against known distributions |
| Small dataset overfitting | High | Open backups such as NTUA are small and can produce inflated conclusions | Use subject-wise validation, confidence intervals, and downgrade claims on small cohorts |
| USP too broad | High | Reviewers can reject the work as an unfocused bundle of ideas | Narrow the claim to region-aware classification plus asymmetry plus calibrated uncertainty; keep severity conditional |
| Reviewer says the work is incremental | High | Classification, CNNs, explainability, and severity linkage already exist separately in the literature | Emphasize the integrated but narrower gap and back it with ablations |
| Explainability not clinically meaningful | Medium | Attractive heatmaps can damage credibility if they do not align with striatal regions | Prefer tabular regional attribution first and validate any image saliency method |
| ANN too simple for publication | Medium | A weak neural baseline can look like a branding choice rather than a scientific need | Benchmark strong classical models first; keep ANN only if it adds clear value |
| Restricted dataset licensing or tiering | High | Some needed data may fall under additional PPMI restrictions | Document access tier, request restricted data only if clearly justified, and preserve compliance records |
| Data leakage across visits | High | Repeated measures can inflate performance dramatically if split incorrectly | Split by subject and document the grouping logic for every experiment |
| Raw-image preprocessing burden delays the project | Medium | Full image pipelines can stall progress before any research question is answered | Start from derived tables or image metadata if available |
| Scanner and site heterogeneity | Medium | Multicenter DaT SPECT can create domain shift and unstable generalization | Record source information, evaluate calibration carefully, and avoid overclaiming site-agnostic performance |
| Label noise or inconclusive cases | Medium | Borderline DAT-SPECT cases can corrupt training and distort confidence | Add explicit uncertainty handling and flag low-confidence cases |
| Weak linkage between imaging and severity | Medium | Even with labels present, imaging may not support strong severity prediction | Keep severity secondary and report negative findings honestly |
| Open backup dataset is not publication-grade | Medium | NTUA can help development, but it cannot fully substitute for PPMI | Use it only for fallback and clearly separate backup work from primary-paper claims |
| Overclaiming clinical impact | High | Medical AI papers fail quickly when the language outruns the evidence | Use screening-support language consistently and avoid diagnostic replacement framing |

## Current Highest-Priority Risks

1. PPMI access and data intake
2. severity label completeness after audit
3. leakage-safe cohort construction
4. novelty compression from existing literature

## Immediate Mitigation Priority

The first practical mitigation is not more modeling. It is obtaining the data, auditing the real schema, and freezing a narrower paper claim before implementation expands.
