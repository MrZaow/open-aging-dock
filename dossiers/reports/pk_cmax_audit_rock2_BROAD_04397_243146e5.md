<!-- task_key=pk_cmax_audit:rock2_BROAD_04397 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Tivozanib -> ROCK2 (`rock2_BROAD_04397`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral PK, and Unbound Plasma Exposure
- **Clinical Dosing Regimen**: `1.34 mg` orally once daily with or without food for 21 days on / 7 days off per 28-day cycle (`FOTIVDA`, OpenFDA; `1.5 mg/day` MTD in Phase I `PMID:21976547` and Phase II `PMID:27771610`).
- **Bioavailability & Clearance (OpenFDA `FOTIVDA`)**: Slow absorption (`median Tmax = 10 h`, range `3–24 h`), no food effect, dose-proportional across `0.89–1.78 mg`, `V/F = 123 L`, `CL/F = 0.75 L/h`, **`t1/2 = 111 h`** (`4.7 days`, `PMID:21976547`) with `6–7-fold` steady-state accumulation by Day 14. Absolute `%F` was not determined via IV comparator (`79%` fecal, `12%` urinary recovery; metabolized by CYP3A4).
- **Total & Unbound Plasma Cmax (OpenFDA)**: Steady-state mean (`%CV`) **`Cmax = 86.9 ng/mL` (`191.0 nM` at MW `454.87`)**, `AUC0-24 = 1,510 ng·h/mL`. Plasma protein binding is **`≥99%`** (`fu ≤ 0.01`, albumin), yielding **unbound `Cmax ≤ 1.91 nM`** (`PK_LOW_EXPOSURE` margin for micromolar off-targets, though sufficient for sub-nM VEGFR).
- **BBB Penetration**: Not a P-gp/BCRP substrate (OpenFDA; inhibits BCRP); `ALogP 5.64`, `PSA 107.74 Å²`, `HBD 2`. Direct human CSF PK was not identified; ocular eye-drop trials (`PMID:41987023`, `PMID:39161751`) confirm systemic exposure is intentionally minimized to avoid oral VEGFR hypertension.

## 2. ChEMBL Properties, ROCK2 Evidence, and Safety Blockers
- **ChEMBL (`CHEMBL1289494`)**: Phase `4`, `oral=true`, `black_box_warning=0`, `withdrawn_flag=false`, first approved `2017`, `MW 454.87`, `ALogP 5.64`, `PSA 107.74`, `1` Ro5 violation (`ALogP > 5`), `QED 0.39`.
- **Targets & ROCK2 Repurposing**: Virtual screening/assay study `PMID:40657111` (2025) identified tivozanib as a repurposable **ROCK inhibitor with 15-fold selectivity for ROCK2 over ROCK1** (exact IC50 not stated in abstract; zero ROCK2 in ChEMBL `993` records). However, primary ChEMBL potencies are picomolar: **MAPK3** (`IC50 = 0.13 nM`), **VEGFR2** (`IC50 = 0.16 nM`), **MAPK1** (`IC50 = 0.18 nM`), **VEGFR1** (`0.21 nM`), **VEGFR3** (`0.24 nM`), **c-Kit** (`1.63 nM`), **PDGFRβ** (`1.72 nM`).
- **Safety Blockers**: Even at `≤1.91 nM` unbound `Cmax`, `0.16–0.24 nM` VEGFR1–3 saturation causes severe **OpenFDA Warnings & Precautions**: **hypertension/hypertensive crisis** (`40–66%`/Grade 3 DLTs in `PMID:21976547`), **cardiac failure**, **cardiac ischemia and arterial thromboembolic events**, **venous thrombosis**, **hemorrhage**, **GI perforation/fistula**, **hepatotoxicity** (Grade 3/4 transaminitis), and **proteinuria** (`78.1%` TRAEs in elderly cohort `PMID:41463162`, `53.1% >75 yr`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `45` total trials (`NCT07852884`, `NCT00563147`), `0` in aging-filtered ClinicalTrials.gov queries.
- **Conclusion**: Picomolar VEGFR1–3 saturation at `≤1.91 nM` unbound drug drives life-threatening cardiovascular, thrombotic, hemorrhagic, and hypertensive toxicities incompatible with chronic ROCK2 geroprotection (`PK_SAFETY_BLOCK`).