<!-- task_key=pk_cmax_audit:rock2_CHEMBL2111040 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Neflumozide -> ROCK2 (`rock2_CHEMBL2111040`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Development Status and Human PK Gaps
- **Clinical Development & Gaps**: Unapproved, discontinued legacy Phase 2 candidate (`P-793913`, `CHEMBL2111040`, `max_phase=2.0`). All major clinical/regulatory repositories returned empty: **OpenFDA not found**, **`0` ClinicalTrials.gov registrations**, and **`0` clinical/PK papers** in EuropePMC (sole hit `PMID:35056151` is an *in silico* ALS molecular-topology review).
- **Zero Human PK**: **Human clinical dose, route, `%F`, `Cmax`, `t1/2`, `fu`, and CSF/brain PK are completely unpublished**, leaving systemic and tissue free concentrations unquantified and unverified (`MW 394.45`, `ALogP 3.88`, `PSA 67.06 Å²`, `HBD 1`, `0` Ro5 violations, `QED 0.56`).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL2111040`)**: `max_phase=2.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 394.45`, `ALogP 3.88`, `PSA 67.06`, `0` Ro5 violations, `QED 0.56`.
- **Targets vs. ROCK2**: **Zero experimental bioactivity records (`tot_act=0`)**, zero annotated mechanisms of action, and zero drug warnings in ChEMBL. Zero experimental `ROCK2` potency; docking `-9.921 kcal/mol` (`md_verdict: null`).
- **Safety Characterization**: No human safety datasets, DLT reports, or experimental off-target IC50s exist in ChEMBL, OpenFDA, ClinicalTrials.gov, or EuropePMC.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered trials (`ct_all=0`, `ct_aging=0`); zero `ROCK2` endpoints.
- **Conclusion**: Complete absence of human dosing, PK (`Cmax`, `%F`, `t1/2`, `fu`), clinical trials, and ChEMBL bioactivity prevents verification of reachable systemic or CNS `ROCK2` exposure (`PK_LOW_EXPOSURE`).