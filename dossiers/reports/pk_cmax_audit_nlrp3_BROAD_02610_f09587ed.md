<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02610 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: LY2801653 (Merestinib) -> NLRP3 (`nlrp3_BROAD_02610`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Exposure, and Human Plasma PK
- **Clinical Dosing Regimen**: Oral `80 mg` (`NCT02711553`, `PMID:34592180`, `PMID:36534523`) or **`120 mg QD` (RP2D)** (`NCT01285037`, `PMID:30833489`). OpenFDA label: not found.
- **Human Plasma Cmax & Clearance (`PMC8495281` / `PMID:34499416`)**:
  - **`80 mg QD` (Part A)**: Day 1 `Cmax = 464 ng/mL` (`840 nM` total at MW `552.54`, `CV 8%`), `AUC0-24 = 4,980 ng·h/mL`, `Tmax = 4 h`, `t1/2 = 10 h`, `CL/F = 12.3 L/h`, `Vz/F = 178 L`; Cycle 2 Day 1 `Cmax = 507–919 ng/mL` (`0.92–1.66 µM`).
  - **`120 mg QD` (Part A, RP2D)**: Day 1 **`Cmax = 571 ng/mL` (`1.03 µM` total, `CV 33%`)**, `AUC0-24 = 6,240 ng·h/mL`, `AUC0-∞ = 7,190 ng·h/mL`, `Tmax = 4 h`, **`t1/2 = 8.92 h`**, `CL/F = 16.7 L/h`, `Vz/F = 215 L`; Cycle 2 Day 1 **`Cmax = 604 ng/mL` (`1.09 µM` total, `CV 37%`)**. Active metabolites `LSN2800870` and `LSN2887652` have `t1/2 = 9–14 h`. Human `%F` and `fu` were not reported.
- **BBB Penetration**: Prolonged survival in intracranial glioblastoma mouse xenografts (`PMID:27364770`), but human CSF/unbound brain `Kpuu` is unquantified (`MW 552.54`, `ALogP 5.75`, `PSA 106.83 Å²`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL3545307`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, **`2` Ro5 violations** (`MW > 500`, `ALogP 5.75`), `QED 0.27`.
- **Targets vs. NLRP3**: Sub-nanomolar type-II multi-oncokinase inhibitor of **AXL (`IC50 = 0.5–2.0 nM`)**, **MERTK (`IC50 = 0.5–0.8 nM`)**, **RON/MST1R (`IC50 = 1.2 nM`)**, and **MET (`IC50 = 1.9–4.7 nM`, `Ki = 2.0 nM`)**, plus FLT3, ROS1, DDR1/2, MKNK1/2 (`PMID:23275061`). Zero `NLRP3` bioactivity in ChEMBL (`49` records); docking `-9.494 kcal/mol` (`STABLE_BINDER`, `RMSD 1.385 Å`).
- **Safety Blockers**: **Hepatotoxicity / reversible Grade 3 transaminase (ALT/AST) elevation** was the primary DLT (`2/16` in `PMID:36534523`; Grade ≥3 ALT/AST in `PMID:34499416` monotherapy), plus Grade ≥3 fatigue (`17%`), elevated alkaline phosphatase, diarrhea, and proteinuria DLT (`PMID:32537847`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `11` oncology trials (`NCT01285037`, `NCT02711553`, `NCT03027284`, `NCT02779738`; `2` terminated: `NCT03292536`, `NCT02920996`); `0` aging/NLRP3 trials.
- **Conclusion**: Hepatotoxicity (Grade 3 transaminase DLTs) and `0.5–2.0 nM` pan-TAM/MET oncokinase blockade (>500–2,000× below `1.09 µM` Cmax) enforce `PK_SAFETY_BLOCK`.