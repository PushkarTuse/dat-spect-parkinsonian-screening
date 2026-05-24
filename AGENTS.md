# Agent Operating Rules

## Research Integrity

- Do not generate fake experimental results, fake cohort counts, fake label distributions, or fake performance numbers.
- Do not invent dataset columns, visit identifiers, ROI names, or severity variables.
- Do not claim access to PPMI, Tier 3 data, or any external dataset unless the files are actually present locally or the access state is explicitly documented.
- Do not describe this project as a diagnostic replacement for clinicians.
- Use language such as `screening support`, `Parkinsonian pattern screening`, `AI-assisted analysis`, or `research pipeline`.
- Do not use `definitive diagnosis`, `clinical replacement`, or `first-ever` claims without hard evidence.

## Dataset Handling

- Treat PPMI as access-controlled and versioned through the LONI/IDA workflow.
- Keep raw medical data out of git and preserve the original downloaded filenames from the source portal.
- Record every dataset assumption, access limitation, and schema uncertainty in `docs/DATASET_RESEARCH.md`.
- Record every confirmed local file group and join key after audit.
- Validate subject identifiers, visit fields, diagnosis labels, and missingness before any modeling.
- Use subject-wise splits to reduce leakage risk across repeated visits.
- If only derived DaTscan tables are available, prefer a documented tabular workflow over pretending raw-image access exists.

## Literature Handling

- Every comparative claim must map to a named paper in `docs/LITERATURE_REVIEW_MATRIX.md`.
- Prefer peer-reviewed or official-source literature over derivative summaries.
- State clearly whether a paper used raw images, derived SBR/ROI features, clinical variables, or multimodal inputs.
- Do not frame novelty as `classification + explainability + severity` unless the exact overlap has been checked against existing DaT SPECT papers.
- Mark uncertain bibliographic details as `Needs verification` instead of guessing.

## Documentation Rules

- Replace shallow template text with evidence-backed content when real sources are available.
- Do not leave filler `TODO` sections in research docs.
- If a dataset is request-only, document the access path and the blocker instead of implying approval.
- If severity labels are incomplete, explicitly downgrade severity to an exploratory or secondary analysis.
- If a claim depends on raw-image access, say so.

## Experiment Rules

- Every experiment must save config, split logic, preprocessing choices, and metrics.
- Every result must identify the dataset version or export date, cohort filters, and leakage controls.
- Do not run training on toy data and present it as evidence for the paper.
- Calibration, severity, and explainability must each have their own validation logic.
- Uncertainty is not a decorative output. It must be evaluated quantitatively.

## Code Rules

- Keep code modular, auditable, and conservative with medical data assumptions.
- Do not hard-code PPMI column names until they are verified from real files.
- Add explicit validation and failure messages for missing required fields.
- Prefer derived-feature pipelines first if raw-image reproducibility is not yet established.
