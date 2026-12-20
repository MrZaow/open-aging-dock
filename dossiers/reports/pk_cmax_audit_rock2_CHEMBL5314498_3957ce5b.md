<!-- task_key=pk_cmax_audit:rock2_CHEMBL5314498 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Zongertinib -> ROCK2 (`rock2_CHEMBL5314498`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen (`HERNEXEOS`, OpenFDA)**: Approved orally once daily with or without food (`120 mg QD` if `<90 kg`; `180 mg QD` if `≥90 kg`) for `HER2`-mutant unresectable/metastatic NSCLC.
- **Bioavailability (%F) & Clearance (OpenFDA, `PMID:41348300` [`NCT05879991`])**: Absolute oral **`%F = 76%`** (`76.2%` in `PMID:41348300`), `Tmax = 2 h` (range `2–6 h`), no clinically significant food effect at `240 mg` (or PPI effect on SDD tablet `PMID:41060706`, `PMID:41060792`). **`t1/2 = 12 h`** (`CL/F = 115 mL/min`, `V/F = 118 L`; IV `CL = 106 mL/min`, `Vd = 138 L`). Eliminated `93%` fecally (`31%` unchanged) and `1.3%` renally via CYP3A4/5 oxidation (`48–62%`), UGT1A4 (`13–25%`), and GSH conjugation (`13–26%`); carbamazepine reduces AUC `63.5%` (`PMID:39727284`).
- **Total & Unbound Plasma Cmax (OpenFDA)**: At `120 mg` PO QD, steady-state geometric mean **`Cmax,ss = 3 µmol/L` (`3,000 nM`; CV `37%`)** and `AUC = 34 µmol·h/L` (dose-proportional `60–360 mg`, `1.3×` `Cmax` accumulation). Plasma protein binding is **`>99%`** (`fu < 0.01`), capping **unbound `Cmax,ss < 30 nM`**.
- **BBB / CNS Penetration**: Demonstrates clinical intracranial activity in HER2-mutant NSCLC brain metastases in Beamion LUNG-1 (`PMID:42017474`, `PMID:43051903`; `NCT04886804`), despite `PSA 122.98 Å²` and `MW 535.61`.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL5314498`)**: `max_phase=3.0` (lagging 2025 US FDA approval), `MW 535.61`, `ALogP 4.42`, `PSA 122.98 Å²`, `HBD 2`, `1` Ro5 violation (`MW > 500`), `QED 0.29`.
- **Targets vs. ROCK2**: Irreversible covalent acrylamide **HER2 (`CHEMBL1824`) inhibitor (`IC50 = 13.0 nM`, `pChEMBL = 7.89`)** with `EGFR IC50 = 579 nM`. Zero experimental `ROCK2` bioactivity in ChEMBL (`2` records); docking `-10.35 kcal/mol` (`md_verdict: null`).
- **OpenFDA Safety Blockers**:
  1. **Hepatotoxicity / DILI**: Severe and life-threatening hepatotoxicity in **`27%`** of patients (`37%` ALT increased, `4.9%` Gr 3 / `1%` Gr 4; `1.4%` Gr 3 / `0.3%` Gr 4 DILI; `0.3%` Gr 3 hepatic failure).
  2. **Left Ventricular Dysfunction**: LVEF decrease in **`6%`** of patients.
  3. **ILD / Pneumonitis & Embryo-Fetal Toxicity**, plus `≥20%` diarrhea (`50%` in Phase Ia `PMID:40030100`), rash, and Grade 3/4 cytopenias.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `22` total trials (`NCT04886804`, `NCT05879991`, `NCT06028464`, `NCT06504862`, `NCT07649941`), `2` in aging query; all oncology/DDI.
- **Conclusion**: Life-threatening hepatotoxicity (`27%`), LVEF decline (`6%`), ILD/pneumonitis, and covalent `13 nM` HER2 inhibition at `<30 nM` free `Cmax` dictate `PK_SAFETY_BLOCK`.