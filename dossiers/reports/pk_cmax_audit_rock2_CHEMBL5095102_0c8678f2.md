<!-- task_key=pk_cmax_audit:rock2_CHEMBL5095102 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Inixaciclib -> ROCK2 (`rock2_CHEMBL5095102`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Development Status and Human PK Gaps
- **Clinical Development & Gaps**: Unapproved Phase 2 oncology candidate (`CHEMBL5095102`, `max_phase=2.0`, neoplasm indication), with **OpenFDA not found**, **`0` ClinicalTrials.gov registrations**, and **`0` compound-specific EuropePMC articles** (`PMID:39469865` is a general CDK2 review mentioning the INN).
- **Zero Human PK**: **Human clinical route, dose, `%F`, `Cmax`, `t1/2`, `fu`, and CSF/BBB PK are completely unpublished** (`MW 480.56`, `ALogP 4.98`, `PSA 66.41 Å²`, `HBD 1`, `0` Ro5 violations, `QED 0.55`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL5095102`)**: `max_phase=2.0`, `oral=false` (unflagged), `black_box_warning=0`, `withdrawn_flag=false`, `MW 480.56`, `ALogP 4.98`, `PSA 66.41`, `0` Ro5 violations, `QED 0.55`.
- **Targets vs. ROCK2**: ChEMBL (`8` pChEMBL records, patent `CHEMBL5728829`) reveals potent, broad-spectrum **pan-CDK and CSF1R inhibition**:
  - **CDK6 (`CHEMBL2508`)**: `IC50 = 1.0 nM` (`pChEMBL = 9.00`)
  - **CDK4 (`CHEMBL331`)**: `IC50 = 2.0 nM` (`pChEMBL = 8.70`)
  - **CDK2/Cyclin A2 (`CHEMBL3038469`)**: `IC50 = 7.0 nM` (`pChEMBL = 8.15`)
  - **CDK5/p25 (`CHEMBL1907600`)**: `IC50 = 27.0 nM` (`pChEMBL = 7.57`)
  - **CDK9/Cyclin K (`CHEMBL3038475`)**: `IC50 = 41.0 nM` (`pChEMBL = 7.39`)
  - **CDK1/Cyclin B**: `IC50 = 73.0 nM` (`pChEMBL = 7.14`)
  - **CSF1R (`CHEMBL1844`)**: `IC50 = 353.0 nM` (`pChEMBL = 6.45`)
  - **Zero experimental `ROCK2` bioactivity** in ChEMBL; docking `-10.986 kcal/mol` (`md_verdict: null`).
- **Safety Blockers**: Low-nanomolar inhibition across `CDK6/4/2` (`1–7 nM`) plus `CDK5/9/1` (`27–73 nM`) causes severe on-target **cell-cycle arrest, neutropenia/myelosuppression, and GI/transcriptional toxicity**, wholly incompatible with chronic geroprotective repurposing.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered trials (`ct_all=0`, `ct_aging=0`); zero `ROCK2` studies.
- **Conclusion**: Cytotoxic `1–7 nM` pan-CDK6/4/2 and `27–73 nM` CDK5/9/1 blockade paired with zero human PK/clinical disclosures enforces `PK_SAFETY_BLOCK`.