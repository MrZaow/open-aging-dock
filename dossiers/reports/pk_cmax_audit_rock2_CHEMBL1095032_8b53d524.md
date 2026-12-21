<!-- task_key=pk_cmax_audit:rock2_CHEMBL1095032 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Letaxaban (TAK-442) -> ROCK2 (`rock2_CHEMBL1095032`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: `10–120 mg` orally BID or `40–160 mg` QD across two large Phase 2 trials: `NCT00641732` in total knee replacement (`N=1,045`, `10` days, `PMID:20886185`) and `NCT00677053` in acute coronary syndrome (`N=2,753`, `24` weeks, `PMID:24671450`; `OpenFDA` not found).
- **PK Data Gaps**: Quantitative human `Cmax`, `%F`, `t1/2`, and plasma protein binding (`fu`) were not reported in retrieved EuropePMC abstracts or CTGov records. In human plasma ex vivo (`PMID:21052010`, `PMID:20410831`), TAK-442 inhibited endogenous FXa (`IC50 = 53 nM`) and prothrombinase (`IC50 = 51 nM`) and doubled PT/aPTT at `0.55–0.59 µM`.
- **BBB Penetration**: High polar surface area (**`PSA = 107.02 Å²`**, `MW 479.99`, `ALogP 2.03`, `HBD 2`, `0` Ro5 violations, `QED 0.68`) predicts poor passive BBB permeability; no human CSF data exist.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL1095032`)**: Phase `2.0`, `oral=false`, `parenteral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` structural alerts.
- **Primary Target vs. ROCK2**: Potent direct **Coagulation factor X (FXa) inhibitor (`Ki = 1.8 nM`, `IC50 = 2.2–3.5 nM`, `pChEMBL = 8.46–8.74`, `CHEMBL244`)**, with `440×` selectivity over thrombin (`IC50 = 1,200 nM`). Zero `ROCK2` or `hERG` bioactivity in ChEMBL (`32` records).
- **Safety Blockers**: In `2,753` stabilized ACS patients (`PMID:24671450`), adding TAK-442 to standard antiplatelet care produced a **dose-dependent increase in bleeding** on the modified ISTH scale (TIMI major bleeding `0.9%` vs `0.5%` placebo) with **no efficacy**, while low doses (`10–20 mg BID`) in `NCT00641732` (`PMID:20886185`) were stopped early for inferior VTE prevention (`39.0%` vs `22.0%` enoxaparin).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `2` completed Phase 2 trials (`NCT00641732`, `NCT00677053`), `0` aging trials; development discontinued.
- **Conclusion**: Potent `1.8 nM` Factor Xa anticoagulant bleeding liability, high `PSA 107.02 Å²`, and unpublished human `Cmax`/`%F`/`fu` mandate `PK_SAFETY_BLOCK`.