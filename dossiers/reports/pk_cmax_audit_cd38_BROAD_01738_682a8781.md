<!-- task_key=pk_cmax_audit:cd38_BROAD_01738 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Exatecan Mesylate -> CD38 (`cd38_BROAD_01738`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Route of Administration, and Human Plasma PK
- **Regulatory Status & Route**: Unapproved standalone small molecule (`CHEMBL1614650`, `max_phase=3.0`, `oral=false`, `parenteral=false` flag; OpenFDA exact search not found—only ADC derivative `DXd` in `DATROWAY` / `datopotamab deruxtecan` matched broad search, which is a distinct linker-payload conjugate).
- **Clinical IV Regimens & PK**: Evaluated exclusively intravenously (`DX-8951f`) in solid tumors and pancreatic cancer:
  - `0.3–0.5 mg/m²/day` IV (30-min infusion, Days 1–5 q21d; `PMID:10963644`, `PMID:11193901`): linear 3-compartment PK, CYP3A4/CYP1A2 hepatic metabolism, predominantly fecal excretion.
  - `2.4 mg/m²` 24-h continuous IV infusion q21d (`PMID:11230496`): linear PK, **`CL ≈ 3 L/h`**, **`Vd ≈ 40 L`**, **`t1/2 ≈ 14 h`**.
  - `5.0 mg/m²` IV over 30 min q21d (`PMID:11595695`): total `CL = 2.1 ± 1.1 L/h/m²`, active lactone `CL = 6.8 ± 2.8 L/h/m²`, lactone:total AUC ratio `0.30 ± 0.08`.
  - Phase III pancreatic trial (`2.0 mg/m²` D1/D8 q21d + gemcitabine, `PMID:16983112`, `n=349`): failed primary OS endpoint (`6.7` vs `6.2 mo`, `P = 0.52`).
- **%F, Cmax, fu, BBB**: No oral human bioavailability (`oral=false`), quantitative `Cmax`/`fu`/CSF values not reported in retrieved EuropePMC abstracts (`MW 435.46`, `ALogP 2.47`, `PSA 107.44 Å²`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL1614650`)**: `max_phase=3.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 435.46`, `ALogP 2.47`, `PSA 107.44`, `0` Ro5 violations, `QED 0.45`.
- **Targets vs. CD38**: Potent **DNA Topoisomerase I (`CHEMBL1781`) poison** (`6×` more potent than SN-38 and `28×` more potent than topotecan in vitro, `PMID:7559102`; overcomes P-gp MDR1 efflux, `PMID:11193901`, `PMID:42832380`). Zero `CD38` bioactivity in ChEMBL (`8` records); docking `-11.23 kcal/mol` (`STABLE_BINDER`, `RMSD 0.991 Å`).
- **Safety Blockers**: Severe **dose-limiting myelosuppression** across all clinical schedules—**Grade 3/4 neutropenia (`30%` vs `15%` in Phase III `PMID:16983112`) and thrombocytopenia (`15%` vs `4%`)**, febrile neutropenia (`PMID:10963644`), granulocytopenia (`PMID:11230496`), liver transaminase elevation (`PMID:11595695`), and **acute pancreatitis** (`PMID:11193901`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `42` total trials (predominantly modern exatecan/DXd ADCs, e.g., `NCT06048718`, `NCT07152782`, `NCT06730100`); `0` aging trials.
- **Conclusion**: Unapproved IV-only cytotoxic Topoisomerase I poison with severe dose-limiting neutropenia and thrombocytopenia enforces `PK_SAFETY_BLOCK`.