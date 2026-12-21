<!-- task_key=pk_cmax_audit:rock2_CHEMBL5095094 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Culmerciclib -> ROCK2 (`rock2_CHEMBL5095094`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral PK, and Human Plasma Exposure
- **Clinical Regimen & Status**: Oral small-molecule CDK2/4/6 inhibitor (`TQB3616`, `Kumoxili`, `CHEMBL5095094`, approved in China Dec 2025, `PMID:42178468`; OpenFDA label not found, `2` FAERS events). Standard clinical dose is **`180 mg` orally once daily** in continuous 28-day cycles (`NCT05375461`, `NCT07795424`, `NCT07900516`).
- **Human Plasma Cmax & Food Effect (`PMID:40520159` / `PMC12163317`, `180 mg` single dose, `N=16`)**:
  - **Fasted (`n=11`)**: **`Cmax = 60.39 ± 37.17 ng/mL` (`135.2 nM` at MW `446.53`)**, `Tmax = 6.0 h`, `AUC0-inf = 3,920.86 h·ng/mL`, **`t1/2 = 71.27 ± 11.83 h`**.
  - **Fed (`n=13`)**: **`Cmax = 75.39 ± 28.34 ng/mL` (`168.8 nM`)**, `Tmax = 7.0 h`, `AUC0-inf = 5,710.59 h·ng/mL` (`+45.65%` AUC; fed/fasted GMR `148.04%` Cmax, `143.13%` AUC0-inf), **`t1/2 = 68.95 ± 10.68 h`**.
  - Across `20–150 mg`, exposure rises slightly more than dose-proportionally; steady state is reached in `~7 days` (`PMID:40520159`). Human `%F`, `PPB`/`fu`, and CSF levels are unpublished.
- **BBB Profile**: `MW 446.53`, `ALogP 3.84`, `PSA 83.79 Å²`, `HBD 2`, `0` Ro5 violations (`QED 0.48`).

## 2. Potency and Oncology Safety Blockers
- **Targets vs. ROCK2**: Sub-nanomolar **CDK4/cyclin D1 (`CHEMBL1907601`, `IC50 = 0.35 nM`, `pChEMBL = 9.46`)**, **CDK6/D1 (`CHEMBL2111455`, `IC50 = 0.49 nM`)**, **CDK2 (`CHEMBL301`, `IC50 = 2.4 nM`)**, and **CDK9/T1 (`CHEMBL2111389`, `IC50 = 12.5 nM`)** inhibitor. Zero experimental `ROCK2` bioactivity in ChEMBL; docking `-10.421 kcal/mol`.
- **Safety Blockers (`NCT05375461`, `PMID:41413016`, `n=194` treated)**: **Grade ≥3 TEAEs occurred in `61.3%`** (`119/194` vs `20.2%` placebo), with **diarrhea (`87.1%`)**, **neutropenia (`80.4%` any grade; `24.7%` Grade ≥3)**, **leukopenia (`79.9%`; `15.0%` Grade ≥3)**, **hypokalemia (`14.4%` Grade ≥3)**, **SAEs (`18.6%`)**, `34.0%` dose reductions, and `59.8%` dose interruptions.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `10` (`culmerciclib`) / `15` (`TQB3616`) oncology trials (`NCT05375461`, `NCT06662773`, `NCT06149611`; `NCT04924192` terminated for business reasons; `1` aging-filtered); zero ROCK2 endpoints.
- **Conclusion**: Cytotoxic cell-cycle myelosuppression and GI toxicity at `~70 h` half-life (`0.35 nM` CDK4) enforce `PK_SAFETY_BLOCK`.