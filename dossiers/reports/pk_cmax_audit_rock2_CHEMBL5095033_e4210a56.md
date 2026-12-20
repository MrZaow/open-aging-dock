<!-- task_key=pk_cmax_audit:rock2_CHEMBL5095033 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Ibcasertib (Chiauranib / CS2164) -> ROCK2 (`rock2_CHEMBL5095033`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Investigational oral capsule `50 mg` once daily (MTD and RP2D in Phase I `NCT02122809`, `PMID:30642372` / `PMC6332596`; Phase 3 SCLC `NCT04830813`; mass balance `NCT05371899`; `OpenFDA` not found).
- **Bioavailability (%F) & Clearance**: Linear, dose-proportional oral PK across `10–65 mg/day` (`PMID:30642372`). After single dosing, median `Tmax = 2.0 h` (`1–4 h`; `1.0 h` at `50 mg`) and terminal `t1/2 = 25.6 ± 6.73 h`, yielding ~2-fold steady-state accumulation by Day 8. Absolute `%F` and human plasma protein binding (`fu`) were not reported in retrieved EuropePMC/PMC sources.
- **Total Plasma Cmax (`PMID:30642372` / `PMC6332596`, `MW = 435.48 g/mol`)**:
  - `50 mg` Day 1 (`n=3`): `Cmax = 756 ± 87 ng/mL` (`1.74 µM`), `AUC0-24h = 7,417 ± 1,380 ng·h/mL`.
  - `50 mg` Day 28 steady state (`n=3`): **`Cmax = 1,118 ± 254 ng/mL` (`2.57 µM`)**, `Ctrough = 467 ± 166 ng/mL` (`1.07 µM`), `Cav = 604 ± 235 ng/mL`, `AUC0-24h = 14,504 ± 5,650 ng·h/mL`.
  - `65 mg` Day 28 (`n=4`, above MTD): `Cmax = 2,238 ± 1,012 ng/mL` (`5.14 µM`).
- **BBB Penetration**: Unverified in humans (`ALogP 6.02`, `PSA 86.47 Å²`, `HBD 2`, `1` Ro5 violation, `QED 0.33`).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL5095033`)**: Phase `3.0`, `oral=false`, `parenteral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `aniline [Dundee]` structural alert.
- **Targets vs. ROCK2**: Potent multi-target oncology inhibitor of **Aurora-B (`CHEMBL2185`)**, **VEGFR1–3 (`CHEMBL2095227`)**, **CSF-1R**, and **PDGFRα (`IC50 = 7.0 nM`, `pChEMBL = 8.15`, `CHEMBL2007`)**. Zero experimental `ROCK2` or `hERG` bioactivity in ChEMBL (`1` activity record).
- **Safety Blockers (`PMID:30642372`)**: Grade 3 hypertension DLTs occurred in `2/4` patients at `65 mg/day`. Across `18` Phase I patients, treatment-related AEs included fatigue (`61.1%`), proteinuria (`44.4%`), hematuria (`38.9%`), hypothyroidism (`38.9%`), hypertriglyceridemia (`33.3%`), hypertension (`33.3%`, `11.1%` Grade 3), neutropenia (`22.2%`, `11.1%` Grade 3), and bilirubin/transaminase elevations (`11.1%–27.8%`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `17` oncology trials (`NCT04830813`, `NCT03901118`, `NCT03245190`, `NCT03974243`; `NCT03074825` & `NCT05336721` terminated), `0` aging trials.
- **Conclusion**: Cytotoxic anti-angiogenic/mitotic kinase inhibition (`7.0 nM` PDGFRα, VEGFR, Aurora-B) with Grade 3 hypertension DLTs, proteinuria, and Grade 3 neutropenia enforces `PK_SAFETY_BLOCK`.