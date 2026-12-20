<!-- task_key=pk_cmax_audit:rock2_CHEMBL4277900 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Crozbaciclib -> ROCK2 (`rock2_CHEMBL4277900`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Development Status, and Preclinical-Only PK
- **Clinical Development & Gaps**: Investigational Phase 2 small-molecule kinase inhibitor (`CHEMBL4277900`, `max_phase=2.0`, neoplasm indication), with **OpenFDA not found**, **`0` ClinicalTrials.gov registrations**, and **`0` human clinical papers** under the INN `crozbaciclib`. Identified in ChEMBL (`CHEMBL4251601` / `PMID:29247857`) as brain-penetrant CDK4/6 inhibitor Compound 11 designed for glioblastoma.
- **Zero Human PK (Preclinical Rodent Only)**: **Human dose, `%F`, `Cmax`, `t1/2`, `fu`, and CSF PK are completely unpublished.** In rats (`CHEMBL4251601` ChEMBL records): oral **`%F = 66.0%`**, `t1/2 = 7.1–8.5 h`, `CL = 34.9 mL/min/kg`, `Vdss = 17.4 L/kg`, `Cmax = 274.26 nM`, `AUC = 886–1,576 ng·h/mL`. In mice (`10 mg/kg` PO, `PMID:29247857`): brain-to-plasma **`Kp = 4.10`** and **`Kp,uu = 0.23`**.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL4277900`)**: `max_phase=2.0`, `oral=false` (unflagged), `black_box_warning=0`, `withdrawn_flag=false`, `MW 488.59`, **`ALogP 6.29` (`1` Ro5 violation)**, `PSA 66.30 Å²`, `HBD 1`, `QED 0.47`.
- **Targets vs. ROCK2**: Flagged `known_primary_target` **CDK6/cyclin D3 (`CHEMBL2111448`, `IC50 = 0.73–1.0 nM`, `pChEMBL = 9.00–9.14`)**, **CDK4/cyclin E1 (`IC50 = 2.62 nM`)**, **CDK4/cyclin D1 (`IC50 = 3.0 nM`)**, and **CDK1/cyclin D3 (`IC50 = 5.36 nM`)**, plus **MAP3K14 (`NIK`, `45 nM`)** and **JAK3 (`154 nM`)**. Zero experimental `ROCK2` bioactivity across `22` pChEMBL records; docking `-12.228 kcal/mol` (`md_verdict: null`).
- **Safety Blockers**: Sub-nanomolar inhibition of `CDK6/4` (`0.73–3.0 nM`) and single-digit-nM `CDK1` (`5.36 nM`) + `NIK`/`JAK3` causes potent mitotic/cell-cycle arrest, severe class-mediated **neutropenia/myelosuppression** and immunosuppression, compounded by high lipophilicity (`ALogP 6.29`) and absent human clinical/PK disclosures.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered trials (`ct_all=0`, `ct_aging=0`); zero `ROCK2` evidence.
- **Conclusion**: Sub-nanomolar `CDK6/4/1` cytotoxic cell-cycle blockade, `ALogP 6.29`, and complete absence of human PK or trial safety data mandate `PK_SAFETY_BLOCK`.