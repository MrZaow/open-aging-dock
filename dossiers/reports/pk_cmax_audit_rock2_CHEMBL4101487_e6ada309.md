<!-- task_key=pk_cmax_audit:rock2_CHEMBL4101487 | type=pk_cmax_audit | verdict=PK_REACHABLE_CHRONIC | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Galicaftor (ABBV-2222 / GLPG2222) -> ROCK2 (`rock2_CHEMBL4101487`)

## Verdict: `PK_REACHABLE_CHRONIC`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: `50–400 mg` orally once daily in Phase 2a cystic fibrosis trials (`NCT03119649` FLAMINGO, `29` days; `NCT03045523` ALBATROSS `300 mg`; `NCT04853368` terminated combo) and healthy volunteer DDI/food studies (`NCT02662452`, `NCT05530278`, `NCT05538585`; `OpenFDA` not found).
- **Bioavailability (%F) & Clearance**: Well absorbed orally (`Tmax = 2.0–3.0 h`, range `0.5–6.0 h` in `NCT03119649`) with dose-proportional accumulation across `50–400 mg QD`. Absolute `%F`, `t1/2`, and human plasma protein binding (`fu`) were not reported in retrieved abstracts or CTGov results.
- **Human Steady-State Plasma Exposure (`NCT03119649`, Day 29, `MW = 559.47 g/mol`)**:
  - `50 mg QD`: `Cmax = 478 ± 128 ng/mL` (`854 nM`), `Ctrough = 48.1 ± 33.7 ng/mL` (`86.0 nM`), `AUC0-24h = 3,850 ng·h/mL`.
  - `100 mg QD`: `Cmax = 1,170 ± 395 ng/mL` (`2,091 nM`), `Ctrough = 132 ± 87.2 ng/mL` (`236 nM`), `AUC0-24h = 9,670 ng·h/mL`.
  - `200 mg QD`: **`Cmax = 2,490 ± 535 ng/mL` (`4.45 µM`)**, `Ctrough = 343 ± 204 ng/mL` (`613 nM`), `AUC0-24h = 22,900 ng·h/mL`.
  - `400 mg QD`: **`Cmax = 5,330 ± 2,700 ng/mL` (`9.53 µM`)**, `Ctrough = 677 ± 659 ng/mL` (`1.21 µM`), `AUC0-24h = 46,400 ng·h/mL`.
- **BBB Penetration**: High polarity (`PSA = 103.32 Å²`, `HBD = 2`), high lipophilicity (`ALogP = 5.72`), and `MW 559.47` (`2` Ro5 violations) indicate peripheral restriction with poor passive BBB penetration; no human CSF data exist.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL4101487`)**: Phase `2.0`, `oral=false`, `parenteral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `QED 0.36`, `0` structural alerts.
- **Primary Target vs. ROCK2**: Non-cytotoxic **CFTR C1 corrector (`EC50 = 5.0 nM`, `pChEMBL = 8.30`, `CHEMBL4051`)**. Zero `ROCK2` or `hERG` bioactivity in ChEMBL (`17` records).
- **Safety Profile**: Benign clinical tolerability across FLAMINGO and ALBATROSS (`PMID:31056441`): **0 deaths and 0 discontinuations due to TEAEs** (`NCT03119649` had `0` SAEs at `50/200/400 mg` and `1/10` CF exacerbation SAE at `100 mg` vs `2/11` placebo).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `11` trials (`5` in aging-broad search including `NCT03119649`, `NCT05530278`, `NCT05538585`).
- **Conclusion**: High micromolar total steady-state exposure (`4.45–9.53 µM` `Cmax`, `0.61–1.21 µM` `Ctrough`) with clean non-cytotoxic tolerability supports `PK_REACHABLE_CHRONIC` for peripheral ROCK2, noting BBB restriction and unpublished `fu`.