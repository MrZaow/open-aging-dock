<!-- task_key=pk_cmax_audit:rock2_CHEMBL4650340 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Trazpiroben (`TAK-906`) -> ROCK2 (`rock2_CHEMBL4650340`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Absolute Bioavailability (%F), and Human Plasma PK
- **Clinical Development & Regimen**: Investigational oral peripherally restricted **dopamine D2/D3 receptor antagonist** (`CHEMBL4650340`, `max_phase=2.0`; OpenFDA returned not found). Evaluated at **`5, 25, and 50 mg` orally twice daily** for `12` weeks in Phase IIb gastroparesis (`NCT03544229`, `n=242`, `PMID:37533380`, failed primary symptom endpoint vs placebo), and `5–300 mg` SD / `50–100 mg` BID MAD in Phase I (`PMID:33462988`/`PMC8451790`, `NCT03237156`).
- **Low Oral `%F` & Rapid Elimination (`NCT04454918`, `NCT03237156`, `PMC8451790`)**:
  - **Absolute oral bioavailability (`NCT04454918`, `50 mg` capsule vs `100 µg` IV `[14C]-TAK-906`)**: **`%F = 9.12%`** (`90% CI: 7.49%–11.10%`), with `94.44%` fecal vs `2.16%` urinary `[14C]` recovery (`Vz/F = 3,545 L`, `CL/F = 404–970 L/h`). Major circulating metabolite `M50` is isophthalic acid (`32.4%` of plasma radioactivity, `PMID:42962361`).
  - **Human Plasma `Cmax` & `t1/2`**: Rapid `Tmax ≈ 0.8–1.8 h` and short **`t1/2 = 1.6–6.0 h`** (`3.89 h` at `50 mg` in `NCT04454918`; `4–11 h` range in `PMC8451790`). Mean `Cmax`: **`2.1 ng/mL` (`4.1 nM`** at MW `517.67`) at `5 mg`, `6.2–6.95 ng/mL` (`12.0–13.4 nM`) at `10 mg`, `10.5–19.8 ng/mL` (`20.3–38.2 nM`) at `25 mg`, **`29.7–35.3 ng/mL` (`57.4–68.2 nM`)** at `50 mg`, `58.2–71.6 ng/mL` (`112–138 nM`) at `100 mg`, and `191.8 ng/mL` (`371 nM`) at `300 mg`. At Day 5 MAD `50 / 100 mg BID`, **`Cavg = 4.8 / 16.7 ng/mL` (`9.3 / 32.3 nM`)** and **`Cmin = 0.3 / 0.7 ng/mL` (`0.58 / 1.35 nM`)** (`PMC8451790`). Human `fu` was not reported.
  - **Transporter DDIs**: Confirmed **OATP1B1/1B3 substrate**—IV rifampin `600 mg` raised trazpiroben `Cmax` **`6.24-fold`** (`89.62` vs `14.37 ng/mL`) and `AUCinf` **`5.16-fold`** (`PMID:35460165`/`PMC9199876`). Esomeprazole had no clinically meaningful effect (`AUC GMR 0.88`, `Cmax GMR 0.87`, `PMID:35218604`/`PMC9099131`).
- **BBB Penetration**: **Peripherally restricted (`P-gp` substrate, zwitterionic carboxylic acid, `MW 517.67`)** with minimal rat/dog brain/CSF penetration and no rat rotarod or FOB CNS deficits up to `30–1,000 mg/kg` (`PMID:34253646`, `PMID:35173492`).

## 2. ChEMBL Properties and Safety Profile
- **ChEMBL (`CHEMBL4650340`)**: `max_phase=2.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 517.67`, `ALogP 4.82`, `PSA 81.16`, `1` Ro5 violation, `QED 0.48`. Zero `ROCK2` bioactivity (`0` ChEMBL activities; docking `-10.16 kcal/mol`, `md_verdict: null`).
- **Safety & Endocrine PD**: Weak hERG inhibition (`IC50 = 15.6 µM`); placebo-corrected `ΔQTcF` stayed `<10 ms` below `~200 ng/mL` (`386 nM`), and Phase IIb TEAEs matched placebo (`41.4%` vs `39.7%`, `PMID:37533380`). However, pituitary D2 blockade induced **`6.1–11.7-fold` acute hyperprolactinemia** (`prolactin Cmax = 98.2–188.9 ng/mL` vs `16.1 ng/mL` placebo) across `5–300 mg` (`PMC8451790`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `8` trials under `TAK-906` (`NCT04831502` withdrawn for business decision); `0` aging trials.
- **Conclusion**: Low oral bioavailability (`9.12%`), rapid clearance (`Cmin 0.58–1.35 nM`), peripheral CNS restriction, acute `6–12×` prolactin elevation, and zero `ROCK2` potency establish `PK_LOW_EXPOSURE`.