<!-- task_key=pk_cmax_audit:rock2_CHEMBL5095028 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: GLPG-0259 -> ROCK2 (`rock2_CHEMBL5095028`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Evaluated in Phase 1 SAD (`1.5–150 mg`), MAD (`20–75 mg` QD ×14 days; `NCT00905138`, `NCT00989703`), and Phase 2 RA (`50 mg` QD ×12 weeks; `NCT01211249`).
- **Measured Human Cmax & PK (`PMID:22950522` / `PMC3585965`)**:
  - `50 mg` single fed oral dose: **`Cmax = 15.2 ng/mL` (`33.1 nM` at MW `458.53`)** for fumarate capsules (`AUC∞ = 542 ng·h/mL`; fasted capsule `-45%` lower) and **`19.8–20.4 ng/mL` (`43.2–44.5 nM`)** for solid-dispersion pellets (`AUC∞ = 670–713 ng·h/mL`).
  - `100 mg` single oral solution: **`Cmax = 31.0–31.8 ng/mL` (`67.6–69.4 nM`)** (`AUC24h = 562–572 ng·h/mL`).
  - Multiple QD dosing (`20–75 mg`): dose-proportional PK with **`~2.5-fold` accumulation** (`t1/2,λz = 26.0 h` SD; `~39 h` MD, range `35.0–41.6 h`; steady state Days 4–8), implying **`~38–51 ng/mL` (`~83–111 nM` total)** steady-state `Cmax` at the Phase 2 `50 mg` QD dose. Exact `%F` (predicted `CL = 54 L/h`, renal `CLR = 9 L/h`) and `fu` were not reported; no methotrexate DDI.
- **BBB Penetration**: High `PSA` (`117.82 Å²`) restricts passive CNS penetration; no human CSF PK data exist.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL5095028`)**: `max_phase=2.0`, `MW 458.53`, `ALogP 2.90`, `PSA 117.82`, `0` Ro5 violations, `QED 0.45`; OpenFDA `404`.
- **Targets vs. ROCK2**: Curated **MAPKAPK5 (`MK5`, `CHEMBL3094`)** inhibitor; zero experimental `ROCK2` bioactivity in ChEMBL (`0` records; docking `-10.339 kcal/mol`).
- **Safety & Outcome**: Well tolerated in healthy males (mild GI discomfort most common AE, `PMID:22950522`), but Phase 2 RA (`50 mg` QD, `n=30`) was **terminated after Part A due to lack of ACR20 efficacy** (`PMID:23161899`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `5` completed Phase 1/2 trials (`NCT00905138`, `NCT00989703`, `NCT01024517`, `NCT01322451`, `NCT01211249`); `0` aging trials.
- **Conclusion**: Low nanomolar total steady-state `Cmax` (`~83–111 nM` at `50 mg` QD), unquantified `fu`, high `PSA` (`117.82 Å²`), and zero ROCK2 potency enforce `PK_LOW_EXPOSURE`.