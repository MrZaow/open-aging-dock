<!-- task_key=pk_cmax_audit:rock2_BROAD_01513 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Doxazosin -> ROCK2 (`rock2_BROAD_01513`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: `1–8 mg` orally once daily for BPH or `1–16 mg` QD for hypertension, requiring `6-hour` BP monitoring after initial/escalated doses (OpenFDA).
- **Bioavailability (%F) & Clearance**: **Oral `%F ≈ 65%`** (`Tmax = 2–3 h`, linear kinetics `2–16 mg`, biphasic `t1/2 ≈ 22 h`, hepatic CYP3A4/2D6/2C9 metabolism, `63%` fecal / `9%` urine; food reduces `Cmax` `18%`, OpenFDA).
- **Total & Unbound Plasma Cmax**: Steady-state **`Cmax = 15.8–16.98 ng/mL` (`35.0–37.6 nM` at `2 mg` QD, PMID:8728346)**, `25.8 ng/mL` (`57.1 nM` at `2 mg` consecutive, PMID:2441160), and **`108 ng/mL` (`239 nM` at MW `451.48` for `8 mg` QD, PMID:2975595)**. Because **`~98%` is bound to plasma proteins** (`fu ≈ 0.02`, OpenFDA), **unbound `Cmax` is `0.75 nM` (`2 mg`) to `4.78 nM` (`8 mg`)** (`~9.6 nM` max at `16 mg`).
- **BBB Penetration**: High polarity (`PSA 112.27 Å²`, `ALogP 1.72`) limits passive BBB flux; human CSF PK is unreported, though central α1/microglial p38-MK2 effects are seen in preclinical/in vitro models (PMID:41828366, PMID:41348991).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL707`)**: Phase `4`, `oral=true`, `black_box_warning=0`, `withdrawn_flag=false`, approved `1990`, `MW 451.48`, `ALogP 1.72`, `PSA 112.27`, `0` Ro5 violations, `QED 0.63`.
- **Targets vs. ROCK2**: Picomolar **α1-adrenergic receptor (`ADRA1A/1B/1D`)** antagonist (`Ki = 0.31–0.63 nM`, `pChEMBL = 9.20–9.51`). Zero experimental `ROCK2` bioactivity in ChEMBL (`79` records); docking `-10.405 kcal/mol` (`md_verdict: null`, unvalidated).
- **Dose-Limiting Hemodynamics**: Complete `ADRA1` saturation at `<1 nM` free drug causes first-dose syncope, orthostatic hypotension, and caused early termination of the **ALLHAT** doxazosin arm due to `25%` higher CVD and doubled **congestive heart failure** vs chlorthalidone (PMID:12045387, PMID:26033778).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `74` total (`9` aging/BPH/HTN: `NCT02369081`, `NCT01390870`, `NCT00535925`); zero ROCK2 trials.
- **Conclusion**: `98%` protein binding caps free `Cmax` at `0.75–4.78 nM` (preventing engagement of unvalidated `ROCK2`), while `0.3 nM` `ADRA1` hypotension/CHF toxicity bars higher dosing (`PK_LOW_EXPOSURE`).