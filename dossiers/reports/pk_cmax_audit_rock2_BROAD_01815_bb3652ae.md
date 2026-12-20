<!-- task_key=pk_cmax_audit:rock2_BROAD_01815 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Flibanserin -> ROCK2 (`rock2_BROAD_01815`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Regimen (OpenFDA `ADDYI`)**: `100 mg` orally once daily **at bedtime only** (daytime dosing elevates hypotension, syncope, accidental injury, and CNS depression risk).
- **Bioavailability (%F) & Kinetics**: Absolute oral **`%F = 33%`**, limited by low aqueous solubility and extensive CYP3A4/CYP2C19 hepatic first-pass metabolism (OpenFDA; PMID:36559120, PMID:34588842). `Tmax = 0.75 h`, `t1/2 ~ 11 h`, steady state by Day 3 with `1.4-fold` AUC accumulation; high-fat meal increases AUC `1.56-fold` (OpenFDA).
- **Total & Unbound Plasma Cmax (OpenFDA)**: Single `100 mg` oral dose yields mean (SD) **`Cmax = 419 (206) ng/mL` (`1,073 nM` at MW `390.41`)** and `AUC_0-inf = 1,543 ng·h/mL`. With **`98%` serum protein binding** (mainly albumin, `fu = 0.02`), **single-dose unbound `Cmax` is `21.5 nM`** (`~25–30 nM` estimated at steady state).
- **BBB Penetration**: Centrally acting CNS drug (`ALogP 3.17`, `PSA 44.27 Å²`; PMID:42044264), though quantitative human CSF concentrations were absent in retrieved abstracts.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL231068`)**: Phase `4` (first approved `2015`), `oral=true`, **`black_box_warning=1`**, `withdrawn_flag=false`, `MW 390.41`, `ALogP 3.17`, `PSA 44.27`, `0` Ro5 violations, `QED 0.74`.
- **Targets vs. ROCK2**: Potent **5-HT1A (`AC50 = 3.0 nM`, `pChEMBL = 8.52`)**, **VMAT2 (`AC50 = 72 nM` rat)**, **D3 (`AC50 = 286 nM`)**, and **α1A-adrenergic (`AC50 = 391 nM`)** ligand. **Zero experimental `ROCK2` bioactivity** in ChEMBL (`51` records; `10` at `pChEMBL >= 5`); docking `-10.135 kcal/mol` with **`md_verdict: null`** (unvalidated by MD).
- **Safety Blockers (OpenFDA + EPMC)**: **FDA Black Box Warning** for **severe hypotension and syncope** when co-administered with **alcohol**, **moderate/strong CYP3A4 inhibitors** (contraindicated), or **any hepatic impairment** (`4.5-fold` AUC increase and `t1/2 = 26 h` in mild hepatic impairment; contraindicated, OpenFDA). Warnings also cover **hypotension/syncope alone**, **CNS depression/somnolence** (PMID:42402429, PMID:38905407), and **CYP2C19 poor metabolizer** sensitivity.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `20` total trials (`NCT01188603`, `NCT00360529`, `NCT01040208`), **`0` aging trials**; zero `ROCK2` trials.
- **Conclusion**: Low free `Cmax` (`21.5 nM`), unvalidated `md_verdict: null` ROCK2 docking, and an FDA Black Box Warning for severe hypotension, syncope, CNS depression, and hepatic/CYP3A4 contraindications enforce `PK_SAFETY_BLOCK`.