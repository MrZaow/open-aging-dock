<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02517 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Lifirafenib (`BGB-283`, `BROAD_02517`) -> NLRP3 (`nlrp3_BROAD_02517`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Development, Dosing, and Human Plasma PK
- **Regulatory & Trials**: Investigational oral RAF dimer/EGFR inhibitor (`CHEMBL4209157`, `max_phase=2.0`; **OpenFDA returned `0` labels/drugsfda**). Registered in `3` Phase I solid-tumor trials (`NCT02610361` `COMPLETED`, `n=131`; `NCT03641586` `COMPLETED`, `n=42`; `NCT03905148` with mirdametinib `TERMINATED` for insufficient efficacy, `n=90`).
- **Dosing & Human PK (`PMID:32182156` / `PMC7325368`)**: Dose escalation (`5–60 mg QD`) established **MTD = `40 mg/day`** and **RP2D = `30 mg/day`** orally in 21-day cycles. Rapid absorption (**median `Tmax = 3 h`**), measurable **`t1/2 = 15–59 h`** (in `3` patients sampled to `72 h`), and substantial multi-dose accumulation (**`3.3–6.1×` for `Cmax`** and **`3.6–7.6×` for `AUC0-9`/`AUC0-24`** from Cycle 1 Day 1 to Cycle 2 Day 1).
- **PK Gaps**: Numerical absolute `Cmax`, oral `%F`, plasma `fu`, and human CSF/BBB PK were not printed in the main open-access text or `NCT03905148` summary (`MW 478.43`, `ALogP 5.30`, `PSA 89.13 Å²`, `HBD 2`, `1` Ro5 violation, `QED 0.42`).

## 2. ChEMBL Potencies, Off-Target Kinome, and Safety Blockers
- **ChEMBL (`CHEMBL4209157`)**: Potently inhibits **B-RAF** (`CHEMBL5145`, **`IC50 = 23.0 nM`**, `pChEMBL = 7.64`) and displays **HepG2 cytotoxicity (`IC50 = 500.0 nM`)**. Also inhibits wild-type A/B/C-RAF, EGFR, **VEGFR2 (`IC50 = 108 nM`)**, DDR1/2, EPHA3, FLT3, ABL1, and RET within 10-fold of BRAFV600E (`PMC7325368`, `PMID:26208524`). **Zero `NLRP3` bioactivity** (docking `-10.443 kcal/mol`, `STABLE_BINDER`, `RMSD 1.215 Å`).
- **Clinical Toxicity (`PMC7325368`, `n=131`; `NCT03905148`, `n=90`)**: Grade ≥3 TEAEs occurred in **`74.3%`** (`26/35`) in escalation and **`70.8%`** (`68/96`) in expansion—driven by **Grade ≥3 hypertension (`17.6%`)**, **fatigue (`9.9%`)**, **Grade 4 reversible thrombocytopenia DLTs (`5/31` evaluable)**, Grade 3 ALT elevation, `70%` dose interruptions/reductions at `40 mg/d`, and `19.8%` AE discontinuations. Combination `NCT03905148` reported febrile neutropenia, thrombocytopenia, acute MI, cardiac failure, AF, and aortic valve disease.

## 3. Audit Conclusion
- Severe Grade ≥3 oncology toxicity (`71–74%`), Grade 4 thrombocytopenia DLTs, `23 nM` B-RAF / `108 nM` VEGFR2 / `500 nM` HepG2 cytotoxicity, and zero NLRP3 potency mandate `PK_SAFETY_BLOCK`.