# Dataset Research

## Purpose

Identify which datasets can realistically support a reproducible DaT SPECT Parkinsonian screening paper, separate strong candidates from weak ones, and document the exact access and scope limits before any modeling begins.

## Decision Standard

A dataset is considered relevant only if it contains dopamine transporter SPECT data or a directly usable DaT-derived analysis layer for Parkinsonian screening. MRI-only, voice-only, gait-only, handwriting-only, and wearable-only datasets are out of scope for the current paper unless they are explicitly listed as unsuitable.

## Data Access Status

### Local repository status

At the time of this review, the repository does **not** contain approved PPMI exports or any other real medical dataset under `data/raw/`. The current project phase is documentation and research planning, so no experimental claims can rely on local data.

### Primary request-access route

The official PPMI access page states that qualified researchers may apply for access to individual-level clinical, imaging, biomarker, and other data through the PPMI / LONI workflow, including signing the data use agreement and submitting an online application:

- PPMI access page: [https://www.ppmi-info.org/access-data-specimens/download-data/](https://www.ppmi-info.org/access-data-specimens/download-data/)
- PPMI FAQ: [https://www.ppmi-info.org/help-and-resources/faqs](https://www.ppmi-info.org/help-and-resources/faqs)

The FAQ also confirms that imaging data include DaTSCAN imaging for PD and control participants. The PPMI Data User Guide states that metadata for images are downloadable in tabular form and the images themselves are available via a separate tool:

- PPMI Data User Guide PDF: [https://www.ppmi-info.org/sites/default/files/docs/PPMI%20Data%20User%20Guide.pdf](https://www.ppmi-info.org/sites/default/files/docs/PPMI%20Data%20User%20Guide.pdf)

For restricted tiers, the current PPMI data access guidelines indicate that Tier 3 requests are handled via `resources@michaeljfox.org`:

- PPMI Data Access Guidelines: [https://www.ppmi-info.org/sites/default/files/docs/PPMI%20Data%20Access%20Guidelines.pdf](https://www.ppmi-info.org/sites/default/files/docs/PPMI%20Data%20Access%20Guidelines.pdf)

### Open backup route

The strongest open backup found in this phase is the NTUA Parkinson Dataset:

- NTUA dataset repository: [https://github.com/ails-lab/ntua-parkinson-dataset](https://github.com/ails-lab/ntua-parkinson-dataset)

Its README states that the dataset includes 78 individuals, 920 DaT scan images, and CSV-based descriptive data with demographics, disease duration, medication, and test scores. This makes it usable for ingestion testing and limited proof-of-concept work, but it remains much smaller and less clinically mature than PPMI.

## Dataset Comparison Matrix

| Dataset | Official URL | Access Type | Open or Request | Modality | DaT SPECT Available | Labels | Severity Data | ROI Support | Asymmetry Support | Subject Count | Data Format | Fit for USP 1 | Fit for USP 2 | Risks | Fit Score |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---:|
| PPMI | https://www.ppmi-info.org/access-data-specimens/download-data/ | Application, DUA, portal-based download | Request | DaTSCAN SPECT, clinical, biomarker, MRI and more | Yes | PD, controls, other research cohorts; exact operational labels depend on approved export | Yes. PPMI user guide documents MDS-UPDRS I-IV and functional scales | High if raw images or derived DaTscan analysis tables are downloaded | High if bilateral striatal measures are present or derivable | Exact DaT subset needs verification after approval; overall study follows thousands of participants | Tabular exports plus separate image download workflow | Very high | Very high, but only after audit | Access delay, join complexity, image-transfer overhead, version drift | 9.5 |
| NTUA Parkinson Dataset | https://github.com/ails-lab/ntua-parkinson-dataset | Public GitHub repository | Open | DaT scan plus MRI, with CSV descriptors | Yes | PD vs non-PD | Partial only. README mentions test scores, but completeness is not guaranteed | Medium. Raw images available, but no curated PPMI-like derived ROI tables | Medium. Bilateral signal could be engineered, not guaranteed as ready-made columns | 78 subjects; 55 PD and 23 controls; 920 DaT images | Folder-based images plus CSV files | Medium | Low to medium | Small cohort, unclear longitudinal structure, incomplete severity coverage | 6.5 |
| Japanese multicenter healthy control database for [123I]FP-CIT SPECT | https://pmc.ncbi.nlm.nih.gov/articles/PMC5993845/ | Published multicenter reference database | Needs verification for image access | Healthy-control FP-CIT SPECT | Yes | Healthy controls only | No disease severity target | Medium to high as a normative reference resource | Medium | 256 healthy controls completed SPECT in the publication | Publication with database context; practical downloadable image access not verified | Low | Low | No PD cases, no classification labels, no public image-delivery route confirmed | 3.5 |
| ENC-DAT normal control database context | https://pmc.ncbi.nlm.nih.gov/articles/PMC5272851/ | Published consortium reference set | Needs verification for direct download | [123I]FP-CIT SPECT healthy controls | Yes | Healthy controls only | No | Medium for normal-range benchmarking | Medium | Original ENC-DAT normal database is reported as 139 healthy controls | Publication and reference database context | Low | Low | Not a full PD-vs-control research cohort, access route not operationally verified | 3.0 |
| UCI Parkinson voice dataset | https://archive.ics.uci.edu/ | Public download | Open | Voice signals | No | PD-related voice labels | No imaging-linked severity for this project | None | None | Not relevant to current imaging question | Tabular voice features | None | None | Wrong modality for a DaT SPECT paper | 0.5 |

## Why PPMI Is Still the Primary Target

PPMI remains the only strong candidate for a publication-grade version of the planned study because it offers the best chance of supporting all of the following within one data ecosystem:

1. DaT SPECT or DaTscan-derived analysis data
2. clinically relevant diagnosis grouping
3. repeated-visit structure
4. MDS-UPDRS-linked severity analyses
5. enough sample size to make calibration and subgroup analysis defensible

The PPMI FAQ confirms that DaTSCAN imaging is included for PD and control subjects. The user guide documents image metadata downloads, a separate image download pathway, and multiple clinical tables including MDS-UPDRS and functional measures. That combination is what makes the full paper concept plausible.

The main caution is that PPMI availability is not the same thing as local readiness. The exact usable cohort depends on what is actually approved and downloaded, whether the visit identifiers line up cleanly between imaging and clinical tables, and whether the DaTscan layer is more practical as raw images or as derived analysis tables.

## Why NTUA Is the Best Backup

The NTUA repository is the best open backup identified in this phase because it is both reachable and explicitly contains DaT scan images. The repository README states:

- 78 individuals
- 55 PD and 23 controls
- 920 DaT scan images
- CSV-based descriptive information including demographics, disease duration, medication, and test scores

That is enough to justify NTUA as:

- a backup ingestion dataset
- a proof-of-concept dataset for ROI engineering experiments
- a contingency plan if PPMI access is delayed

It is **not** enough to replace PPMI for the main paper because the cohort is small, the label structure is less standardized, and the completeness of severity-linked data is unclear.

## NTUA Local Status

The NTUA dataset has been locally extracted under:

```text
data/raw/ntua/ntua-parkinson-dataset-master
```

The Git clone path originally failed on Windows because the upstream repository contains filenames with characters that are invalid on Windows, such as angle brackets. A downloaded ZIP extraction was used instead, and problematic image paths were skipped during extraction. The audit therefore records the **local extracted dataset**, not the theoretical upstream repository state.

Current local audit outputs:

- `experiments/results/ntua_dataset_audit.json`
- `experiments/results/ntua_dataset_audit.csv`
- `experiments/logs/ntua_dataset_audit.log`
- `data/processed/ntua_manifest.csv`

Current local audit summary:

| Item | Local Audit Value |
|---|---:|
| Total subjects | 78 |
| PD subjects | 55 |
| Non-PD subjects | 23 |
| DaT images | 920 |
| MRI images | 40,511 |
| Metadata CSV files | 2 |
| Unreadable images found by audit | 0 |
| Image extension discovered | `.png` |

DaT image counts match the NTUA README: 590 PD DaT images and 330 non-PD DaT images. MRI counts are lower than the README after local extraction: 30,604 PD MRI images and 9,907 non-PD MRI images were found locally, compared with README counts of 32,706 and 10,381. This difference is consistent with the skipped problematic extracted images and is recorded as local missingness rather than silently corrected.

Metadata files found:

- `PD Patients/pd_subject_info.csv`
- `Non PD Patients/npd_subject_info.csv`

The metadata CSVs are usable for availability flags and descriptive audit, but they should not yet be treated as clean severity labels. NTUA remains a reduced backup dataset for PD vs non-PD image ingestion and leakage-safe baseline development.

## Best Dataset for USP 1

**PPMI** is the best dataset for USP 1.

USP 1 asks for an integrated classification-plus-explainability-plus-severity workflow. Even if raw-image explainability is delayed, PPMI still gives the best route to a coherent integrated study because the same ecosystem is expected to contain DaTscan information, diagnosis-relevant cohort definitions, and clinical severity measures. NTUA does not offer the same confidence in severity-linked follow-up or dataset governance.

## Best Dataset for USP 2

**PPMI** is also the best dataset for USP 2, but with a qualification.

USP 2 is more dependent on:

- bilateral caudate and putamen signal
- stable ROI feature extraction
- asymmetry calculation
- uncertainty validation on a non-trivial cohort
- severity linkage

PPMI is the only identified dataset that plausibly supports all five. However, the exact operational form matters. If raw images are difficult to obtain or standardize, then the practical PPMI entry point should be the DaTscan analysis tables and clinically linked CSV exports rather than a raw-image-only pipeline.

## Dataset Limitations

### PPMI limitations

- Access is controlled and can delay implementation.
- Exact column names and download package names must be verified after approval.
- Imaging and clinical data may require careful joining across participant and visit fields.
- Raw-image workflows may require a separate image portal process and materially more storage and preprocessing work than table-based analysis.
- Severity analysis depends on whether visit-matched MDS-UPDRS rows are complete enough for the selected cohort.

### NTUA limitations

- Small subject count.
- No verified longitudinal design in the project README.
- Severity-related variables exist in principle, but completeness and harmonization are unclear.
- Higher risk of overfitting and publication-level skepticism if used as the main dataset.

### Japanese healthy-control database limitations

- Strong as a reference study, weak as a main ML dataset.
- No PD cases for classification.
- Direct downloadable image access was not verified in this phase.

### ENC-DAT limitations

- Very useful for quantification and normal-reference context.
- Not sufficient by itself for the target paper because it is control-centric rather than a full screening cohort.

## Practical PPMI Intake Plan

The safest operational order is:

1. **PPMI derived DaTscan analysis tables** and linked clinical tables
2. **PPMI raw DaTscan image metadata**
3. **PPMI raw images** only if table-based work is insufficient or the explainability extension becomes necessary

This order reduces the chance of getting blocked by image transfer, reconstruction assumptions, or storage burden before the team has even audited the usable cohort.

## Expected Local Layout After Access Is Granted

The project should not guess current PPMI export filenames because portal packaging can change. The safer rule is to preserve the original filenames and place them under a stable local directory layout:

```text
data/raw/ppmi/
  ida_exports/
    clinical/
      diagnosis/
      participant_status/
      mds_updrs/
      functional_scales/
    datscan/
      metadata/
      analysis/
      visual_interpretation/
  images/
    datscan/
      original_export_filenames_preserved_here
```

Minimum required content groups for the first audit:

- participant identifier fields
- visit/timepoint fields
- diagnosis labels
- DaTscan analysis or SBR-related tables
- MDS-UPDRS-related tables
- functional severity scales such as Hoehn and Yahr or Schwab and England if present in the export

The PPMI user guide confirms that MDS-UPDRS parts I-IV and Modified Schwab and England Activities of Daily Living are documented within the clinical data structure, and that image metadata are downloadable while images are delivered through a separate tool.

## Draft PPMI Access Email

If a manual email is needed in addition to the portal workflow, the request should stay narrow and professional:

```text
To: resources@michaeljfox.org
Subject: Request for guidance on PPMI DaTSCAN and linked clinical data access

Dear PPMI Data Access Team,

My name is Pushkar Tuse. I am preparing an academic research project on interpretable DaT SPECT analysis for Parkinsonian pattern screening. The planned work focuses on DaTSCAN imaging or DaTscan-derived analysis tables, bilateral striatal uptake features, hemispheric asymmetry, calibrated uncertainty, and severity-linked clinical analysis using visit-matched clinical measures where available.

I would like guidance on the most appropriate access path for:
1. DaTSCAN image metadata and/or derived DaTscan analysis tables
2. Linked diagnosis-related clinical tables
3. MDS-UPDRS and related severity measures needed for visit-level analysis
4. Any additional approvals required if the relevant imaging or linked clinical data fall under a restricted tier

I understand that all use would follow the PPMI Data Use Agreement and that the project is intended for research and screening-support analysis only.

Thank you for your guidance.

Best regards,
Pushkar Tuse
```

## Decision

The paper is feasible **only if** PPMI access is approved or a sufficiently rich derived PPMI export is obtained.

Without PPMI, the project is still feasible in a reduced form using NTUA as a backup for ingestion, feature engineering, and limited classification work, but the publication strength drops sharply, especially for severity estimation and reviewer confidence.

## Assumptions That Must Be Rechecked After Download

- Which PPMI tables contain the exact diagnosis labels needed for the paper
- Which visit fields reliably align imaging and clinical tables
- Whether DaTscan-derived analysis tables already contain bilateral caudate and putamen measures
- Whether asymmetry should be computed from raw bilateral values or from pre-standardized outputs
- Whether MDS-UPDRS coverage is strong enough for a severity endpoint rather than an exploratory analysis

## Next Actions

1. Apply for or complete PPMI access through the official route.
2. Once approved, copy the downloaded exports into `data/raw/ppmi/` without renaming the original files.
3. Audit the actual schema before any modeling.
4. If access is delayed, use the NTUA dataset as the open backup for ingestion validation and early feature-pipeline testing.
