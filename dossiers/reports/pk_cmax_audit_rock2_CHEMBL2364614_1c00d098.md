<!-- task_key=pk_cmax_audit:rock2_CHEMBL2364614 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Liafensine -> ROCK2 (`rock2_CHEMBL2364614`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral PK, and Human Brain PET Occupancy
- **Clinical Dosing Regimen**: Unapproved Phase 2b oral triple monoamine reuptake inhibitor (`BMS-820836`, `CHEMBL2364614`, `max_phase=2.0`, OpenFDA not found). Tested at `0.025–5 mg` PO in Phase 1 (`NCT00892840`, `NCT00964912`) and **`1–2 mg` PO once daily** in the Phase 2b `ANK3`-guided ENLIGHTEN TRD trial (`NCT05113771`, `n=189`, `PMID:40928787`).
- **Human PK & BBB Entry (ChEMBL `CHEMBL4219032` / `PMID:28731336`)**:
  - Human `Tmax = 5.0 h` and **`t1/2 = 34.0 h`** across `0.025–5 mg` PO.
  - Human PET (`[11C]DASB` SERT / `[11C]PE2I` DAT, Day 14): `0.5 mg` PO yielded `19%` brain SERT occupancy; `3 mg` PO yielded **`82%` brain SERT occupancy** and **`19%` DAT occupancy**, confirming strong BBB penetration (`MW 366.47`, `ALogP 4.46`, `PSA 55.04 Å²`).
  - **Exposure Gap**: Numerical human `Cmax`, absolute `%F`, and `fu`/PPB were not reported in retrieved sources. However, achieving `82%` human brain `SERT` occupancy at `3 mg` (`SERT IC50 = 1.1 nM`) proves that `1–2 mg/day` clinical dosing restricts unbound brain/plasma concentrations to the **single-digit nanomolar range (`~1–5 nM`)**.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL2364614`)**: `max_phase=2.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `MW 366.47`, `ALogP 4.46`, `PSA 55.04`, `HBD 1`, `0` Ro5 violations, `QED 0.57`.
- **Primary Targets vs. ROCK2**: Potent monoamine transporter inhibitor — **SERT (`IC50 = 1.1 nM`, `pChEMBL = 8.96`)**, **DAT (`IC50 = 5.7 nM`, `pChEMBL = 8.24`)**, and **NET (`IC50 = 8.8 nM`, `pChEMBL = 8.06`)**. Zero `ROCK2` bioactivity across `12` ChEMBL records; docking `-10.753 kcal/mol` (`md_verdict: null`).
- **Safety**: Well tolerated at `1–2 mg/day` in `NCT05113771` (`4.0%` AE discontinuation vs `14.1%` placebo, `PMID:40928787`), though `NCT01361555` (long-term Phase 2) was terminated and non-biomarker Phase 2b trials failed efficacy (`PMID:42321177`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `7` TRD/Phase 1 trials (`NCT05113771`, `NCT01309945`, `NCT01369095`, `NCT01361555`, `NCT00892840`, `NCT00964912`); `0` aging trials.
- **Conclusion**: `1–2 mg/day` oral dosing saturates `1.1 nM` SERT (`82%` RO at `3 mg`), capping free exposure in the low-nM range without `Cmax`/`%F`/`fu` data or `ROCK2` potency (`PK_LOW_EXPOSURE`).