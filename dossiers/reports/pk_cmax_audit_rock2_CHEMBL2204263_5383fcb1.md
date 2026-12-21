<!-- task_key=pk_cmax_audit:rock2_CHEMBL2204263 | type=pk_cmax_audit | verdict=PK_REACHABLE_CHRONIC | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: JNJ-41443532 -> ROCK2 (`rock2_CHEMBL2204263`)

## Verdict: `PK_REACHABLE_CHRONIC`

## 1. Dosing, Oral PK, and Chronic Regimen
- **Clinical Regimen & Trials**: Investigational orally bioavailable **CCR2 antagonist** (`CHEMBL2204263`, `max_phase=2.0`, OpenFDA label not found) evaluated across `3` completed trials (`195` total participants): `NCT01106469` SAD/MAD (`25–1,500 mg` PO QD, `N=74`), `NCT01105780` sex/race/age PK (`250 mg` PO, `N=32`), and `NCT01230749` Phase 2 T2DM (`250 mg` and `1,000 mg` PO BID for 28–29 days, `N=89`, `PMID:24798870`).
- **Human PK Profile (`PMID:24798870`)**:
  - Rapid oral absorption (`median Tmax = 2 h`) and **`mean t1/2 ≈ 8 h`** at both `250 mg` and `1,000 mg BID`, with slightly more than dose-proportional systemic plasma exposure.
  - **PK Gaps**: Exact numerical human `Cmax`, absolute `%F`, `PPB`/`fu`, and CSF/brain concentrations were not printed in the retrieved abstract, though `500–2,000 mg/day` chronic oral dosing and `8 h` half-life support sustained trough-to-peak peripheral exposure.
- **BBB & Physicochemistry**: Balanced Ro5 properties (`MW 482.53`, `ALogP 2.52`, `PSA 94.56 Å²`, `HBD 3`, `0` Ro5 violations, `QED 0.59`); `PSA 94.6 Å²` and `HBD 3` favor peripheral over CNS partitioning.

## 2. ChEMBL Potency and Clinical Safety Profile
- **Targets vs. ROCK2**: Human **C-C chemokine receptor type 2 (`CHEMBL4015`)** antagonist (`IC50 = 30.0 nM`, `pChEMBL = 7.52`; mouse `CCR2` `Ki = 9,600 nM`). Zero experimental `ROCK2` bioactivity in ChEMBL; docking `-9.991 kcal/mol`.
- **Safety (`NCT01230749`, `PMID:24798870`)**: Generally well tolerated over 28–29 days in T2DM patients with similar TEAE rates across groups (`9/23` other AEs at `250 mg BID`, `4/22` at `1,000 mg BID`, `6/22` placebo). **`0/23` SAEs at `250 mg BID`** (significant reductions in 24-h WMG and FPG); `1/22` SAE (`cerebrovascular accident` and `headache`) occurred at the high `1,000 mg BID` dose (`0/22` placebo).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `3` completed trials (`1` aging-filtered: `NCT01230749`); zero ROCK2 endpoints.
- **Conclusion**: Multi-week `250 mg BID` chronic oral dosing (`t1/2 ~8 h`, `0` Ro5 violations, `0/23` SAEs at `250 mg BID`) establishes `PK_REACHABLE_CHRONIC` for peripheral evaluation (noting unpublished numerical `Cmax`/`%F`/`fu` and `30 nM` CCR2 co-engagement).