<!-- task_key=pk_cmax_audit:rock2_CHEMBL5800160 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Brimarafenib -> ROCK2 (`rock2_CHEMBL5800160`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Development Status, and Human Plasma Exposure
- **Clinical Development & Regimen**: Unapproved, discontinued Phase 1/2 oral RAF dimer inhibitor (`BGB-3245`, `CHEMBL5800160`, `max_phase=2.0`, OpenFDA not found). All `3` registered trials were **`TERMINATED`** (`NCT04249843` `n=109`, `5–60 mg PO QD`, monotherapy **MTD = `40 mg QD`**; `NCT05580770` `n=23` + mirdametinib, **terminated for lack of tolerability**, BGB-3245 **MTD = `10 mg QD`**; `NCT06194877` `n=13`, terminated for funding).
- **Human Plasma Concentrations (`NCT05580770`)**: Cycle 1 Day 1 plasma concentrations at `1 h` (`61.9–139.9 ng/mL`) and `2 h` (`74.9–321.2 ng/mL`, **`155–666 nM` at MW `482.42`**) were reported across cohorts 1–5. Absolute `%F`, steady-state `Cmax`, `t1/2`, `fu`, and CSF/BBB PK were not disclosed (`MW 482.42`, `ALogP 4.22`, `PSA 101.58 Å²`, `HBD 3`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL5800160`)**: `max_phase=2.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `MW 482.42`, `ALogP 4.22`, `PSA 101.58`, `0` Ro5 violations, `QED 0.48`.
- **Targets vs. ROCK2**: Inhibits **RAF1 (`CHEMBL1906`, `IC50 = 190.0 nM`, `pChEMBL = 6.72`)** and **BRAF (`CHEMBL5145`, `IC50 = 1,200.0 nM`, `pChEMBL = 5.92`)** (`PMID:41199020`). Zero experimental `ROCK2` bioactivity in ChEMBL (`2` records); docking `-10.764 kcal/mol` (`md_verdict: null`).
- **Safety Blockers**: Severe clinical toxicity across both posted Phase 1/2 datasets:
  - **`NCT04249843` (monotherapy)**: **`27/42` (`64.3%`)** Phase 1a patients had SAEs (`2/4` at `5 mg`, `8/12` at `10 mg`, `5/7` at `15 mg`, `3/7` at `25 mg`, `5/8` at `40 mg`, **`4/4` at `60 mg`**), including **intestinal ischemia, small intestinal/intestinal obstruction, colitis, rectal hemorrhage, and pneumonia**, plus frequent AST/ALT elevations (`6/31` at 5–25 mg), thrombocytopenia, neutropenia, and QT prolongation (`1/7` at `15 mg`).
  - **`NCT05580770` (+ mirdametinib)**: **`16/23` (`69.6%`)** had treatment-emergent SAEs (sepsis, pneumonia, large intestinal obstruction, pyrexia), terminating the trial for lack of tolerability.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `3` terminated oncology trials (`NCT04249843`, `NCT05580770`, `NCT06194877`), `0` in aging queries; zero `ROCK2` endpoints.
- **Conclusion**: `64–70%` SAE rates (GI ischemia/obstruction/hemorrhage, hepatotoxicity, cytopenias, QTc), tolerability termination, and `190 nM` RAF1 blockade impose a definitive `PK_SAFETY_BLOCK`.