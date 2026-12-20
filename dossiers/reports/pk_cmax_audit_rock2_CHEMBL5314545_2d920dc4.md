<!-- task_key=pk_cmax_audit:rock2_CHEMBL5314545 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Tibremciclib -> ROCK2 (`rock2_CHEMBL5314545`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Dosing, Human Plasma Exposure, and BBB Data
- **Clinical Dosing & Trials**: Investigational oral **CDK4/6 inhibitor** (`BPI-16350`, `Comina`; OpenFDA `not_found_or_404`) evaluated in Phase Ia/Ib (`NCT03791112`, `50–500 mg` PO QD, `N=102`, `PMID:40403388`, `PMC12148727`), healthy food-effect (`NCT05316259`, `N=24`), and Phase III **TIFFANY** (`NCT05433480`, `N=274`, **`400 mg` PO QD** + fulvestrant, `PMID:40742733`).
- **Human Plasma PK (`PMID:40403388`, `PMC12148727`)**:
  - Dose-proportional across `50–500 mg QD`. At RP2D **`400 mg QD`** (`n=4`): single-dose **`Cmax = 196 ng/mL` (`378 nM` at `MW 518.62`)**, `Tmax = 9.48 h`, `AUC0-t = 11,437 ng·h/mL`, **`t1/2 = 39.9 h`** (`35.9–51.1 h` across cohorts), `CL/F = 33.7 L/h`, `Vd/F = 1,828 L`.
  - Steady-state multiple dosing at **`400 mg QD`** (`n=4`): **`Cmax = 355 ng/mL` (`684.5 nM`)**, `Tmax = 6.97 h`, `AUC0-τ = 7,689 ng·h/mL`, `CL/F = 52.7 L/h`, `Rac(Cmax) = 1.8`, `Rac(AUC) = 2.2` (`500 mg` steady-state `Cmax = 476 ng/mL` = `917.8 nM`). Human `%F` and `fu` were not reported.
- **BBB Penetration**: Preclinically achieved a **~6-fold brain-to-plasma ratio in mice** (`PMID:None (2022) A novel potent CDK4/6 inhibitor BPI-16350...`; `ALogP 4.94`, `PSA 75.00 Å²`, `HBD 1`); human CSF concentrations not reported.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL5314545`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `1` Ro5 violation (`MW > 500`), `QED 0.39`, `0` ChEMBL bioactivities (`0` ROCK2; docking `-11.282 kcal/mol`).
- **On-Target CDK4/6 Potency**: Picomolar/low-nM inhibition of **CDK6-cyclin D1 (`IC50 = 0.4 nM`)**, **CDK4-cyclin D1 (`IC50 = 1.1 nM`)**, `CDK4-D3` (`4.2 nM`), `CDK6-D3` (`10.2 nM`) (`PMID:41943159`).
- **Safety Blockers**:
  - In Phase III (`NCT05433480`, `PMID:40742733`), `400 mg QD` + fulvestrant caused **Grade ≥3 neutropenia (`15.2%` vs `5.6%`), Grade ≥3 anemia (`12.0%` vs `4.4%`), and Grade ≥3 hypokalemia (`12.0%` vs `0%`)**.
  - In Phase Ia/Ib (`PMID:40403388`), **Grade ≥3 TEAEs occurred in `52.6%` (`41/78`) in Phase Ib**, with `70.5%–75.0%` elevated creatinine (Grade 3 DLT at `500 mg`), `15.4%` Grade ≥3 hypertriglyceridemia, `66.7%` neutropenia (`14.1%` Grade ≥3), `3.8%` Grade ≥3 diarrhea, and CDK4/6i-associated vortex keratopathy (`PMID:40229836`).

## 3. Audit Conclusion
- Chronic cytotoxic `0.4–1.1 nM` CDK4/6 cell-cycle arrest at `684.5 nM` total `Cmax` drives `52.6%` Grade ≥3 toxicities, neutropenia, anemia, and hypokalemia (`PK_SAFETY_BLOCK`).