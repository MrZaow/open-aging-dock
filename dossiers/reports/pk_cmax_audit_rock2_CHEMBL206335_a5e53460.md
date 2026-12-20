<!-- task_key=pk_cmax_audit:rock2_CHEMBL206335 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Razaxaban -> ROCK2 (`rock2_CHEMBL206335`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Absorption, and Human PK Gaps
- **Clinical Development Status**: Discontinued Phase 2 oral direct Factor Xa inhibitor (`BMS-561389`, `DPC 906`, `CHEMBL206335`, `max_phase=2.0`, OpenFDA not found, `0` CT.gov trials), superseded clinically by apixaban (`BMS-562247`, `PMID:21318583`). Evaluated in a Phase II orthopedic surgery VTE prophylaxis trial (`PMID:16156684`, `PMID:16305517`, `PMID:15341703`).
- **PK & Formulation Liabilities**: ChEMBL reports Caco-2 permeability `5.56 µcm/s` and `2aPTT = 6.1 µM`. Elevated gastric pH precipitates the poorly soluble free base and impairs oral absorption, requiring tartaric-acid tablet modification (`PMID:16715389`, `PMID:18182257`). Preclinically, razaxaban undergoes extensive NADH-dependent reductive 1,2-benzisoxazole ring-opening to benzamidine metabolite `M1` with biliary elimination (`34–44%` bile vs `3–13%` urine in rats/dogs, `PMID:17984286`). **Quantitative human `Cmax`, `%F`, `fu`, `t1/2`, and CSF values were not reported** in retrieved abstracts (`PMID:15771420` notes high human free fraction qualitatively).
- **BBB Penetration**: High `PSA = 120.03 Å²` (`MW 528.47`, `ALogP 4.25`, `HBD 2`, `1` Ro5 violation, `QED 0.32`) disfavors CNS penetration.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL206335`)**: `max_phase=2.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `132` bioactivity records.
- **Primary Target vs. ROCK2**: Picomolar **Coagulation Factor X (`CHEMBL244`) inhibitor (`Ki = 0.19 nM`, `pChEMBL = 9.72`)** — `known_primary_target` flagged! Also inhibits prothrombin (`Ki = 540 nM`). Zero `ROCK2` bioactivity across `132` ChEMBL records; docking `-9.963 kcal/mol` (`md_verdict: null`).
- **Safety Blockers**: Picomolar `0.19 nM` FXa blockade (`91%` ex vivo FXa inhibition and `2.2–2.3×` aPTT/PT prolongation in rabbits, `PMID:17323133`) poses an unacceptable **hemorrhage / major and intracranial bleeding hazard** for non-anticoagulant chronic ROCK2 repurposing (`PMID:39868562`, `PMID:36700520`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` trials on ClinicalTrials.gov (pre-registry Phase 2 era, replaced by apixaban).
- **Conclusion**: Picomolar `0.19 nM` Factor Xa anticoagulant bleeding liability, discontinued clinical status, and missing human `Cmax`/`%F`/`fu` enforce `PK_SAFETY_BLOCK`.