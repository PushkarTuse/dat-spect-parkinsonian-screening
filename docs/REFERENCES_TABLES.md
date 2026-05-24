# References Tables

## Datasets Table

| Dataset | URL | Access | Open or Request | Primary Use Case | Fit for Our Project |
|---|---|---|---|---|---|
| PPMI | https://www.ppmi-info.org/access-data-specimens/download-data/ | Application, DUA, portal download | Request | Primary publication dataset for DaT SPECT, diagnosis-linked analysis, severity-linked analysis | Best overall fit |
| PPMI FAQ | https://www.ppmi-info.org/help-and-resources/faqs | Public web guidance | Open | Confirm access process, imaging availability, and general data structure | Essential access and scope reference |
| PPMI Data User Guide | https://www.ppmi-info.org/sites/default/files/docs/PPMI%20Data%20User%20Guide.pdf | Public PDF | Open | Confirm image metadata workflow, DaTscan group structure, and MDS-UPDRS presence | Essential planning reference |
| PPMI Data Access Guidelines | https://www.ppmi-info.org/sites/default/files/docs/PPMI%20Data%20Access%20Guidelines.pdf | Public PDF | Open | Clarify tiered access and restricted data request route | Important for compliance and access planning |
| NTUA Parkinson Dataset | https://github.com/ails-lab/ntua-parkinson-dataset | Public GitHub repository | Open | Backup dataset for open DaT scan access and ingestion testing | Best open backup |
| Japanese multicenter healthy control database for [123I]FP-CIT SPECT | https://pmc.ncbi.nlm.nih.gov/articles/PMC5993845/ | Publication/database reference | Needs verification for direct image access | Normative reference and asymmetry benchmarking context | Supporting reference only |
| ENC-DAT normal control database context | https://pmc.ncbi.nlm.nih.gov/articles/PMC5272851/ | Publication/database reference | Needs verification for direct image access | Normal control quantification context | Supporting reference only |
| UCI Parkinson voice dataset | https://archive.ics.uci.edu/ | Public download | Open | Parkinson-related non-imaging benchmark only | Explicitly unsuitable for the DaT SPECT paper |

## Papers Table

| Paper | URL or DOI | Open Access or Restricted | Primary Use Case | Relevance to Our USP |
|---|---|---|---|---|
| Automatic classification and prediction models for early Parkinson's disease diagnosis from SPECT imaging | https://doi.org/10.1016/j.eswa.2013.11.031 | Restricted | ROI/SBR-based early PD classification and prognosis | Strong overlap with ROI-feature classification baseline |
| Automatic detection of Parkinsonism using significance measures and component analysis in DaTSCAN imaging | https://doi.org/10.1016/j.neucom.2013.01.054 | Restricted | Automated DaTscan image classification | Shows image-based classification is not new |
| High-Accuracy Classification of Parkinson's Disease Through Shape Analysis and Surface Fitting in 123I-Ioflupane SPECT Imaging | https://doi.org/10.1109/JBHI.2016.2547901 | Restricted | Shape-driven DaTscan classification | Competes with region-aware imaging analysis claims |
| Comparison of machine learning and semi-quantification algorithms for (I123)FP-CIT classification | https://doi.org/10.1186/s40658-017-0196-1 | Open access | ML versus semiquantitative DaT classification | Important benchmark against simple ROI-feature baselines |
| Semiquantitative Analysis of Dopamine Transporter Scans in Patients With Parkinson Disease | https://doi.org/10.1097/RLU.0000000000001885 | Open via PMC | Clinical ROI/parameter interpretation | Supports anatomically grounded feature selection |
| Machine Learning Based Classification Using Clinical and DaTSCAN SPECT Imaging Features: A Study on Parkinson's Disease and SWEDD | https://ieeexplore.ieee.org/document/8502866 | Restricted | Clinical plus DaT feature discrimination of PD and SWEDD | Overlaps with multimodal feature use |
| Artificial Neural Network-Based Prediction of Outcome in Parkinson's Disease Patients Using DaTscan SPECT Imaging Features | https://doi.org/10.1007/s11307-019-01334-5 | Restricted | ANN outcome prediction using DaTscan features | Key overlap with ANN plus severity-linked ambition |
| DaTscan SPECT Image Classification for Parkinson's Disease | https://arxiv.org/abs/1909.04142 | Open preprint | Raw-image CNN classification | Shows classification-only CNN framing is already crowded |
| The Combination of DAT-SPECT, Structural and Diffusion MRI Predicts Clinical Progression in Parkinson's Disease | https://doi.org/10.3389/fnagi.2019.00057 | Open access | Imaging-linked clinical progression prediction | Relevant for severity/progression linkage |
| An Explainable Machine Learning Model for Early Detection of Parkinson's Disease using LIME on DaTscan Imagery | https://arxiv.org/abs/2008.00238 | Open preprint | Explainable DaTscan classification | Direct overlap with explainability framing |
| Robust Bayesian Analysis of Early-Stage Parkinson's Disease Progression Using DaTscan Images | https://doi.org/10.1109/TMI.2020.3031478 | Open via PMC | Longitudinal progression modeling | Relevant to severity and progression logic |
| Improved motor outcome prediction in Parkinson's disease applying deep learning to DaTscan SPECT images | https://doi.org/10.1016/j.compbiomed.2021.104312 | Restricted | Deep-learning prediction of motor outcome | Strong overlap with severity-linked imaging ambition |
| An Ensemble of CNN Models for Parkinson's Disease Detection Using DaTscan Images | https://doi.org/10.3390/diagnostics12051173 | Open access | Ensemble CNN PD classification | Important CNN baseline overlap |
| Explainable AI to improve acceptance of convolutional neural networks for automatic classification of dopamine transporter SPECT | https://doi.org/10.1007/s00259-021-05569-9 | Open via PMC | Explainable CNN classification in clinically uncertain parkinsonism | Direct overlap with explainability and clinical acceptance |
| Machine Learning for Early Parkinson's Disease Identification within SWEDD Group Using Clinical and DaTSCAN SPECT Imaging Features | https://doi.org/10.3390/jimaging8040097 | Open access | SWEDD-focused imaging plus clinical ML | Relevant subgroup comparator |
| Serial changes of I-123 FP-CIT SPECT binding asymmetry in Parkinson's disease | https://doi.org/10.3389/fneur.2022.976101 | Open access | Longitudinal asymmetry analysis | Core support for asymmetry as a meaningful derived feature |
| Automated identification of uncertain cases in deep learning-based classification of dopamine transporter SPECT | https://doi.org/10.1007/s00259-023-06566-w | Restricted abstract | Uncertainty detection for DAT-SPECT classification | Direct competitor on uncertainty-aware screening support |
| Incorporating label uncertainty during the training of convolutional neural networks improves performance for the discrimination between certain and inconclusive cases in dopamine transporter SPECT | https://doi.org/10.1007/s00259-024-06988-0 | Open via PMC / Springer | Label uncertainty handling in DAT-SPECT CNN training | Strong overlap with uncertainty component |
| Feature engineering-based analysis of DaTSCAN-SPECT imaging-derived features in the detection of SWEDD and Parkinson's disease | https://www.sciencedirect.com/science/article/pii/S0045790624001691 | Restricted abstract | Engineered-feature classification for PD and SWEDD | Close overlap with feature engineering angle |
