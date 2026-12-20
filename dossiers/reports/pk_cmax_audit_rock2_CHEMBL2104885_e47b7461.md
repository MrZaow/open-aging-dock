<!-- task_key=pk_cmax_audit:rock2_CHEMBL2104885 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Romergoline -> ROCK2 (`rock2_CHEMBL2104885`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Development Status and Human PK Gaps
- **Clinical Development & Gaps**: Unapproved, discontinued legacy Phase 2 ergoline derivative (`CHEMBL2104885`, `max_phase=2.0`). All major clinical and regulatory APIs returned empty: **OpenFDA not found**, **`0` ClinicalTrials.gov registrations**, and **`0` compound-specific EuropePMC studies** (the sole match `PMID:29920656` is a general Cochrane review of antipsychotics for delirium).
- **Zero Human PK**: **Human clinical dose, route, `%F`, `Cmax`, `t1/2`, `fu`, and CSF/brain PK are completely unpublished**, leaving systemic and CNS exposure unverified (`MW 350.42`, `ALogP 1.00`, `PSA 68.44 Å²`, `HBD 2`, `0` Ro5 violations, `QED 0.79`).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL2104885`)**: `max_phase=2.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 350.42`, `ALogP 1.00`, `PSA 68.44`, `0` Ro5 violations, `QED 0.79`.
- **Targets vs. ROCK2**: **Zero experimental bioactivity records (`tot_act=0`)**, zero annotated mechanisms of action, and zero drug warnings in ChEMBL. Zero experimental `ROCK2` potency; docking `-10.181 kcal/mol` (`md_verdict: null`).
- **Safety Characterization**: No human trial safety data, DLT disclosures, or experimental off-target IC50s are available in ChEMBL, OpenFDA, ClinicalTrials.gov, or EuropePMC.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered trials (`ct_all=0`, `ct_aging=0`); zero `ROCK2` endpoints.
- **Conclusion**: Complete absence of human dosing, PK (`Cmax`, `%F`, `t1/2`, `fu`), clinical trials, and ChEMBL bioactivity prevents verification of reachable `ROCK2` exposure (`PK_LOW_EXPOSURE`).