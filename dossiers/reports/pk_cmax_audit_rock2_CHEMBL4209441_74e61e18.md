<!-- task_key=pk_cmax_audit:rock2_CHEMBL4209441 | type=pk_cmax_audit | verdict=PK_REACHABLE_CHRONIC | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Sofnobrutinib -> ROCK2 (`rock2_CHEMBL4209441`)

## Verdict: `PK_REACHABLE_CHRONIC`

## 1. Dosing, Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Phase 1 SAD (`5–900 mg` oral suspension; `300 mg` tablet fasted/fed) and 14-day MAD (`50, 150, 300 mg` BID fed tablets) in healthy adults (`PMID:39523516` / `PMC11551066`).
- **Verified Human Plasma Cmax & PK (`PMC11551066` Table 4)**:
  - **SAD (fasted suspension)**: `Cmax = 28.6 ng/mL` (`5 mg`) -> `980 ng/mL` (`100 mg`) -> `2,598 ng/mL` (`300 mg`) -> **`5,746 ng/mL` (`11.53 µM` at MW `498.52`)** (`900 mg`); `Tmax = 2.5–4.0 h`, `t1/2 = 7.3–9.0 h` (`100–900 mg`). Tablet relative BA vs suspension: `0.535` fasted, `1.11` fed (`300 mg` fed tablet `Cmax = 2,274 ng/mL` = `4.56 µM`).
  - **MAD Day 14 steady state (fed tablet)**:
    - `50 mg` BID: `Cmax = 153 ng/mL` (`306.9 nM`), `Ctrough = 86.7 ng/mL` (`173.9 nM`), `t1/2 = 9.8 h`.
    - `150 mg` BID: `Cmax = 526 ng/mL` (`1.06 µM`), `Ctrough = 176 ng/mL` (`353.0 nM`), `t1/2 = 8.4 h`.
    - `300 mg` BID: **`Cmax = 1,583 ng/mL` (`3.18 µM`)**, **`Ctrough = 457 ng/mL` (`916.7 nM`)**, `AUC12h = 9,550 ng·h/mL`, `t1/2 = 10.2 h` (accumulation `1.15–1.54×`, steady state `≤Day 7`). Exact `%F` and `fu` unpublished.
- **BBB Penetration**: High `PSA` (`136.77 Å²`, `HBA 10`, `HBD 3`) strongly limits passive BBB entry; no CNS/CSF PK data.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL4209441`)**: `max_phase=2.0`, `MW 498.52`, `ALogP 3.41`, `PSA 136.77`, `0` Ro5 violations, `QED 0.32`; OpenFDA `404`, CT.gov `0` (non-US trial).
- **Targets vs. ROCK2**: Selective non-covalent **BTK** (`CHEMBL5251`) inhibitor (`IC50 = 0.39–90.0 nM`; `CD69 IC50 = 1,200 nM`). Zero `ROCK2` bioactivity in ChEMBL (`9` records; docking `-10.334 kcal/mol`).
- **Safety**: Clean Phase 1 profile—**0 Grade ≥3 AEs, 0 SAEs, 0 discontinuations, 0 cardiac arrhythmias, 0 bleeding AEs** (`hERG IC50 = 24,000 nM`, `pChEMBL = 4.62`). However, `50–300 mg` BID produced `50.8–98.0%` ex vivo basophil inhibition (`IC50 = 54–57 ng/mL`; B-cell `IC50 = 187.2 ng/mL`), indicating potent peripheral B-cell/basophil immunosuppression.

## 3. Audit Rationale
- **Conclusion**: Verified micromolar steady-state human exposure (`3.18 µM` `Cmax`, `917 nM` `Ctrough` at `300 mg` BID) with zero SAEs/bleeding/arrhythmias supports `PK_REACHABLE_CHRONIC` for non-CNS studies (caveated by `PSA 136.77 Å²`, unmeasured `fu`, `0.39 nM` BTK immunosuppression, and unverified ROCK2 activity).