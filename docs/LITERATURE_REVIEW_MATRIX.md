# Literature Review Matrix

## Purpose

Map the closest DaT SPECT Parkinsonian imaging papers to the proposed project, identify what is already well covered, and isolate the parts of the current idea that are still defensible.

## Critical Reading Rules

- A paper is only considered directly relevant if DaT SPECT or [123I]FP-CIT / ioflupane imaging is central to the task.
- A paper that uses severity as an **input** is not the same as a paper that predicts severity as an **output**.
- A paper that uses asymmetry descriptively is not the same as a paper that builds asymmetry into a predictive model.
- A paper that reports high accuracy but no calibration or no external logic remains incomplete for screening-support claims.

## Core Matrix

| Paper Title | Year | URL or DOI | Open Access or Restricted | Dataset Used | Method | Task | ROI Used | Explainability | Severity Estimation | Asymmetry | Uncertainty | Metrics | Weakness | Relation to Our USP |
|---|---:|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Automatic classification and prediction models for early Parkinson's disease diagnosis from SPECT imaging | 2014 | https://doi.org/10.1016/j.eswa.2013.11.031 | Restricted abstract, widely indexed | PPMI | Statistical modeling and classical ML on four SBR features | Early PD vs healthy classification and risk/prognostic modeling | Yes, bilateral caudate and putamen SBR | No | Partial, prognosis-linked rather than full severity modeling | Not a central contribution | No | Accuracy, sensitivity, specificity, AUC, risk prediction | Strong ROI baseline, but no explanation or calibration layer | Very close to the ROI-feature backbone of our plan; weak overlap on uncertainty and explanation |
| Automatic detection of Parkinsonism using significance measures and component analysis in DaTSCAN imaging | 2014 | https://doi.org/10.1016/j.neucom.2013.01.054 | Restricted abstract | Virgen de la Victoria cohort plus PPMI | Component analysis and significance-based pattern extraction | Parkinsonism detection from DaTSCAN images | Indirect, image-pattern rather than named ROI table | No | No | Not central | No | Classification metrics and validation across two datasets | Older image-analysis paper; limited clinical interpretability | Shows that automated image classification is not new, but does not cover uncertainty or severity |
| High-Accuracy Classification of Parkinson's Disease Through Shape Analysis and Surface Fitting in 123I-Ioflupane SPECT Imaging | 2017 | https://doi.org/10.1109/JBHI.2016.2547901 | Restricted | PPMI | Shape analysis and surface fitting on striatal uptake patterns | PD vs control classification | Yes, but through shape descriptors instead of simple SBR tables | No | No | Indirect morphology-based asymmetry potential, not explicit | No | Accuracy, ROC-style discrimination | Strong image-shape idea, but no uncertainty, no severity, no explanation | Overlaps with region-aware imaging analysis, but not with uncertainty-calibrated workflow |
| Comparison of machine learning and semi-quantification algorithms for (I123)FP-CIT classification: the beginning of the end for semi-quantification? | 2017 | https://doi.org/10.1186/s40658-017-0196-1 | Open access | PPMI plus local clinical database | SVM-based ML versus semi-quantitative SBR classification | Normal vs abnormal DaT classification | Yes, SBR features from putamen and caudate | No | No | Limited | No | Accuracy, variance across repeated nested CV | Explicitly argues that ML gains over semi-quantification may be modest | Important reviewer anchor: ROI-feature classification is already strong, so our novelty must come from asymmetry and uncertainty rather than basic classification |
| Semiquantitative Analysis of Dopamine Transporter Scans in Patients With Parkinson Disease | 2018 | https://doi.org/10.1097/RLU.0000000000001885 | Open via PMC | PPMI plus independent outpatient cohort | Semiquantitative parameter analysis | PD discrimination and biomarker interpretation | Yes | No | No | Limited, semiquantitative parameter comparison | No | Sensitivity, specificity, diagnostic discrimination | Not a machine learning paper; no calibration or explanation | Useful for clinically grounded feature selection and ROI validation, not a direct competitor on ML framing |
| Machine Learning Based Classification Using Clinical and DaTSCAN SPECT Imaging Features: A Study on Parkinson's Disease and SWEDD | 2018 | https://ieeexplore.ieee.org/document/8502866 | Restricted | PPMI | Enhanced probabilistic neural network and comparator ML models | PD vs SWEDD / mixed diagnostic discrimination | Yes, four DaT-derived imaging features plus clinical variables | No | No, UPDRS used as input not target | Not central | No | Accuracy, sensitivity, specificity | Uses clinical + imaging features but not a transparent pipeline | Close to the multimodal feature idea; does not cover explanation, calibrated uncertainty, or severity as output |
| Artificial Neural Network-Based Prediction of Outcome in Parkinson's Disease Patients Using DaTscan SPECT Imaging Features | 2019 | https://doi.org/10.1007/s11307-019-01334-5 | Restricted | PPMI | ANN using DaTscan imaging features, with clinical outcome prediction | Outcome / motor progression prediction | Yes, feature-based | No | Yes, outcome prediction linked to clinical status | No explicit asymmetry emphasis | No | Outcome prediction error and association analyses | Strong overlap with ANN plus severity-linked ambition | Major warning for our project: ANN + DaTscan + clinical outcome is already published, so we cannot sell that as first-in-class |
| DaTscan SPECT Image Classification for Parkinson's Disease | 2019 | https://arxiv.org/abs/1909.04142 | Open preprint | PPMI | InceptionV3 transfer learning | PD vs normal classification | No explicit ROI structure | No | No | No | No | Accuracy-style image classification reporting | Preprint, classification-focused, limited clinical framing | Shows raw-image CNN classification is already crowded and cannot be the main novelty claim |
| The Combination of DAT-SPECT, Structural and Diffusion MRI Predicts Clinical Progression in Parkinson's Disease | 2019 | https://doi.org/10.3389/fnagi.2019.00057 | Open access | PPMI de novo PD cohort | Multimodal imaging integration and covariance analysis | Clinical progression and severity linkage | DAT signal used, but not as a simple ROI-only pipeline | No | Yes | Not central | No | Progression/severity association and prediction metrics | Multimodal study; not a clean DaT-only pipeline | Relevant because it already links DAT-SPECT to severity/progression, though not through our ROI/asymmetry/uncertainty framing |
| An Explainable Machine Learning Model for Early Detection of Parkinson's Disease using LIME on DaTscan Imagery | 2020 | https://arxiv.org/abs/2008.00238 | Open preprint | PPMI | VGG16 with LIME | Early PD classification with post hoc explanation | No explicit ROI-weighted model | Yes, LIME | No | No | No | Classification metrics plus example explanations | Explainability is post hoc and no calibration or severity layer is present | One of the closest overlaps to USP 1; weak overlap on asymmetry and uncertainty |
| Robust Bayesian Analysis of Early-Stage Parkinson's Disease Progression Using DaTscan Images | 2021 | https://doi.org/10.1109/TMI.2020.3031478 | Open via PMC | Longitudinal PPMI DaTscan images | Bayesian longitudinal disease progression modeling | Progression subtype discovery and relation to MDS-UPDRS III | Yes, multiple regions of interest over time | No | Yes, through progression subtype differences and UPDRS linkage | Not the main signal | Bayesian uncertainty internally, but not calibration for case-level screening | Progression modeling statistics and longitudinal validation | Strong progression paper, not a screening-support classifier | Relevant to severity/progression direction, but not to explicit uncertainty-calibrated classification |
| Improved motor outcome prediction in Parkinson's disease applying deep learning to DaTscan SPECT images | 2021 | https://doi.org/10.1016/j.compbiomed.2021.104312 | Restricted abstract | Longitudinal PPMI | Deep learning using DaTscan images plus clinical measures | Motor outcome prediction | No explicit ROI-first structure | No | Yes | No | No | Prediction error measures and outcome improvement analysis | Outcome-oriented and not explainable | Another reason to avoid claiming novelty for severity-linked DaTscan prediction alone |
| An Ensemble of CNN Models for Parkinson's Disease Detection Using DaTscan Images | 2022 | https://doi.org/10.3390/diagnostics12051173 | Open access | PPMI | Ensemble of VGG16, ResNet50, InceptionV3, Xception with fuzzy fusion | PD classification | No explicit ROI logic | No | No | No | No | Accuracy, precision, sensitivity, specificity, F1 | Strong classification result but weak clinical transparency | Strengthens the case that pure CNN accuracy is not enough for our paper to stand out |
| Explainable AI to improve acceptance of convolutional neural networks for automatic classification of dopamine transporter SPECT in the diagnosis of clinically uncertain parkinsonian syndromes | 2022 | https://doi.org/10.1007/s00259-021-05569-9 | Open via PMC | Large clinical DAT-SPECT cohort with external PPMI testing | CNN plus layer-wise relevance propagation | Normal vs Parkinson-typical reduction in clinically uncertain cases | Yes, explanation is judged against striatal signal | Yes, LRP | No | Indirectly, through clinically meaningful striatal patterns | Not a formal calibration paper | Accuracy, sensitivity, specificity, external testing | No severity layer; explanation still post hoc | One of the closest papers to our combined explainability story; our differentiator must be asymmetry plus calibrated uncertainty |
| Machine Learning for Early Parkinson's Disease Identification within SWEDD Group Using Clinical and DaTSCAN SPECT Imaging Features | 2022 | https://doi.org/10.3390/jimaging8040097 | Open access | PPMI | Clustering and feature-space reduction on imaging plus clinical variables | PD identification within SWEDD-focused setting | Yes, four DaT-derived imaging features | No | No, clinical scores are inputs | No explicit asymmetry framing | No | Accuracy, sensitivity, specificity in SWEDD-focused analysis | SWEDD subgroup is interesting but sample structure is limited | Relevant for subgroup discrimination and multimodal feature use, but not for calibrated screening workflow |
| Serial changes of I-123 FP-CIT SPECT binding asymmetry in Parkinson's disease: Analysis of the PPMI data | 2022 | https://doi.org/10.3389/fneur.2022.976101 | Open access | PPMI | Longitudinal asymmetry analysis on SBR values | Natural history of asymmetry over four years | Yes, bilateral SBR-derived asymmetry | No | Correlation with clinical measures examined, not a prediction system | Yes, central contribution | No | Longitudinal change analysis and correlation tests | Not an ML classifier | Critical support for asymmetry as a defensible feature, but does not combine asymmetry with uncertainty-aware classification |
| Diagnosis of Parkinson syndrome and Lewy-body disease using 123I-ioflupane images and a model with image features based on machine learning | 2022 | https://doi.org/10.1007/s12149-022-01759-z | Open via PMC | Two-center Japanese clinical cohort | ML on visual/image-derived features such as symmetry and comma-dot patterns | PS/PD/DLB vs non-PS/PD/DLB | Yes, through expert-inspired image features | Limited, feature semantics rather than post hoc XAI | No | Yes, symmetry/asymmetry is one feature | No | AUC and diagnostic accuracy | Broader syndrome task, not PD-only and not uncertainty-calibrated | Strong evidence that symmetry/asymmetry-style imaging features are clinically sensible |
| Automated identification of uncertain cases in deep learning-based classification of dopamine transporter SPECT to improve clinical utility and acceptance | 2024 | https://doi.org/10.1007/s00259-023-06566-w | Restricted abstract, details available via Springer page | Large clinical development dataset with PPMI external test sample | CNN plus explicit uncertainty detection module | Identify cases likely to be misclassified or clinically uncertain | Not ROI-centric | No direct XAI, focus is uncertainty utility | No | No | Yes, central contribution | Accuracy, sensitivity, specificity, uncertain-case utility | Does not address severity or bilateral ROI features | One of the clearest precedents for uncertainty-aware DAT-SPECT screening; our work must integrate this with region-aware features rather than pretend uncertainty is new by itself |
| Incorporating label uncertainty during the training of convolutional neural networks improves performance for the discrimination between certain and inconclusive cases in dopamine transporter SPECT | 2024 | https://doi.org/10.1007/s00259-024-06988-0 | Open via PMC / Springer | Clinical routine dataset plus PPMI and MPH external datasets | CNN training strategies that expose label disagreement | Certain vs inconclusive case discrimination and robust classification | Not ROI-first | No | No | No | Yes, central contribution | Balanced accuracy and inconclusive-case utility | Focused on label uncertainty, not severity or interpretable regional features | Important competitor for the uncertainty part of our idea; our gap is not "uncertainty exists" but "uncertainty integrated with bilateral ROI/asymmetry pipeline" |
| Feature engineering-based analysis of DaTSCAN-SPECT imaging-derived features in the detection of SWEDD and Parkinson's disease | 2024 | https://www.sciencedirect.com/science/article/pii/S0045790624001691 | Restricted abstract | PPMI-derived imaging and clinical features | Feature engineering plus multiple supervised and ensemble classifiers | PD vs SWEDD, PD vs healthy, healthy vs SWEDD | Yes, derived imaging features | No | No | Some derived ratio features, but asymmetry is not the central claim | No | Standard classification metrics | Still classification-centric; unclear calibration and explanation discipline | Close to our feature-engineering angle, which means our paper must be sharper about uncertainty and clinical reporting |

## Closest Papers to USP 1

The closest overlaps to USP 1 are:

1. **An Explainable Machine Learning Model for Early Detection of Parkinson's Disease using LIME on DaTscan Imagery**
2. **Explainable AI to improve acceptance of convolutional neural networks for automatic classification of dopamine transporter SPECT**
3. **Artificial Neural Network-Based Prediction of Outcome in Parkinson's Disease Patients Using DaTscan SPECT Imaging Features**
4. **Improved motor outcome prediction in Parkinson's disease applying deep learning to DaTscan SPECT images**

These papers collectively show that classification, explanation, and severity/progression linkage have already been explored, even if not within one identical pipeline.

## Closest Papers to USP 2

The closest overlaps to USP 2 are:

1. **Automatic classification and prediction models for early Parkinson's disease diagnosis from SPECT imaging**
2. **Comparison of machine learning and semi-quantification algorithms for (I123)FP-CIT classification**
3. **Serial changes of I-123 FP-CIT SPECT binding asymmetry in Parkinson's disease**
4. **Automated identification of uncertain cases in deep learning-based classification of dopamine transporter SPECT**
5. **Incorporating label uncertainty during the training of convolutional neural networks**

These do not duplicate USP 2 exactly, but they cover its major building blocks separately enough that the original wording is too broad.

## Papers Using ROI Features

- Prashanth et al. 2014
- Taylor & Fenner 2017
- Tinaz et al. 2018
- Mabrouk et al. 2018
- Tang et al. 2019
- Khachnaoui et al. 2022

Takeaway: ROI/SBR-based DaT work is already established. Reviewers will expect the project to do more than simply feed left/right striatal values into a classifier.

## Papers Using Asymmetry

- Jeong et al. 2022
- Yoshikawa et al. 2022 diagnostic feature paper
- several semiquantitative traditions discussed in Tinaz et al. 2018

Takeaway: asymmetry is a defensible feature, but not a novelty claim on its own.

## Papers Using ANN or CNN

- DaTscan SPECT Image Classification for Parkinson's Disease (2019)
- Tang et al. 2019 ANN outcome prediction
- Adams et al. 2021 deep outcome prediction
- Sarkar et al. 2022 ensemble CNN
- Buchert et al. explainable and uncertainty-focused CNN studies

Takeaway: a paper centered on "we used ANN/CNN on DaTscan" is already too weak.

## Papers Involving Severity Estimation or Progression

- Tang et al. 2019
- Garcfa-Diaz et al. 2019 multimodal progression paper
- Zhou et al. 2021
- Adams et al. 2021

Takeaway: severity or progression linkage is possible, but it is already in the literature and usually requires careful longitudinal framing.

## Papers With Explainability

- LIME DaTscan paper (2020)
- LRP-based clinically uncertain parkinsonism paper (2022)

Takeaway: explainability is necessary for credibility, but not enough for novelty.

## Gap Summary

After reviewing the closest DaT SPECT literature, the most defensible remaining gap is **not**:

- classification alone
- ANN or CNN use alone
- explainability alone
- severity prediction alone

The gap that still looks viable is a narrower integrated pipeline that:

1. starts from bilateral striatal signal that can be audited directly
2. makes hemispheric asymmetry explicit rather than implicit
3. treats uncertainty calibration as a primary output for case triage
4. keeps severity modeling conditional on verified label completeness
5. produces a conservative screening-support report instead of a raw classifier score

That is why the refined USP must be narrower than the original two candidates.
