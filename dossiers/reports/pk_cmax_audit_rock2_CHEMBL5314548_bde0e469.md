<!-- task_key=pk_cmax_audit:rock2_CHEMBL5314548 | type=pk_cmax_audit | verdict=PK_REACHABLE_CHRONIC | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Usnoflast -> ROCK2 (`rock2_CHEMBL5314548`)

## Verdict: `PK_REACHABLE_CHRONIC`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Status & Regulatory**: Phase 2 oral small-molecule **NLRP3 inflammasome** inhibitor (`ZYIL1`, `OpenFDA` `404`, `0` FAERS; `6` CT.gov trials: `NCT04731324`, `NCT04972188`, `NCT05186051`, `NCT05981040`, `NCT06398808` completed; `NCT07023835` Phase 2 ALS `n=240` `50–75 mg` BID x `36 weeks` active).
- **Human Plasma Cmax & PK (`PMID:36065092` / `PMC10087697`, `PMID:37577847`)**:
  - **FIH SAD (`25–400 mg` fasted PO, `N=30`, `PMC10087697`)**: Rapid absorption (`Tmax = 1.0–1.5 h`), `t1/2 = 5.7–6.5 h`, low `CL/F = 0.9–1.2 L/h`, renal unchanged excretion, dose-proportional PK: `25 mg` `Cmax = 3.2 µg/mL` (`7.93 µM`), `50 mg` `5.7 µg/mL` (`14.1 µM`), `100 mg` `11.5 µg/mL` (`28.5 µM`), `250 mg` `30.4 µg/mL` (`75.3 µM`), `400 mg` `45.1 µg/mL` (`111.8 µM`).
  - **MAD Day 14 (`12.5, 50, 100 mg BID`, `N=18`, `PMC10087697`)**: Steady-state `Cmax,ss1 = 2.0 µg/mL` (**`4.96 µM`** at `12.5 mg BID`), **`8.1 µg/mL` (`20.07 µM` at `50 mg BID`)**, and **`16.4 µg/mL` (`40.64 µM` at `100 mg BID`)**; `AUC0-24BID = 23.5, 97.7, 181.5 µg·h/mL`; marginal accumulation (`RAUC = 1.4–1.6`).
  - **CAPS Phase 2a (`50 mg BID x 7d`, `PMID:37577847`)**: Steady-state `Cavg = 2.5–4.2 µg/mL` (`6.2–10.4 µM`), `Ctrough = 1.4–2.5 µg/mL` (`3.5–6.2 µM`). Absolute `%F` and human plasma `fu` were not numerically reported in `PMC10087697`.
- **BBB / Human CSF Penetration (`PMID:40511876`, `PMID:39074525`)**: Favorable CNS profile (`MW 403.55`, `ALogP 3.11`, `PSA 78.51 Å²`, `HBD 2`, `0` Ro5 violations, `QED 0.81`). In Phase 2 ALS (`NCT05981040`, `25–75 mg BID x 12 weeks`, `N=24`, `PMID:40511876`), **`71%` of Usnoflast-treated patients achieved CSF drug concentrations above the therapeutic target** (`microglia IL-1β IC50 = 43 nM`, `PMID:39074525`).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL5314548`)**: `max_phase=2.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `1` bioactivity (**NLRP3 `CHEMBL1741208` `IC50 = 8.8 nM`, `pChEMBL = 8.06`**). Zero experimental `ROCK2` bioactivity; docking `-9.842 kcal/mol`.
- **Safety**: Benign tolerability across SAD (`1` AE in 30 subjects), 14-day MAD (`11` mild AEs in 6/18), CAPS (`5` mild unrelated TEAEs), and 12-week ALS (`0` treatment-emergent SAEs or deaths, `PMID:40511876`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `6` healthy/CAPS/UC/ALS trials (`NCT07023835`, `NCT05981040`, `NCT05186051`, `NCT06398808`, `NCT04972188`, `NCT04731324`).
- **Conclusion**: High multi-micromolar steady-state plasma exposure (`20.1–40.6 µM` total `Cmax`, `3.5–6.2 µM` `Ctrough`), verified human CSF penetration (`71%` above `43 nM` target), and clean 12-week chronic tolerability justify `PK_REACHABLE_CHRONIC` (noting `ROCK2` bioactivity remains unvalidated experimentally and `%F`/`fu` unpublished).