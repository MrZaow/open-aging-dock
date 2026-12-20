<!-- task_key=pk_cmax_audit:rock2_CHEMBL5314420 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Tuspetinib -> ROCK2 (`rock2_CHEMBL5314420`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Development Status, and Human PK Gaps
- **Clinical Development & Regimen**: Unapproved Phase 1/2 oral multikinase inhibitor for relapsed/refractory or newly diagnosed acute myeloid leukemia (`HM43239`, `CHEMBL5314420`, `max_phase=2.0`, OpenFDA not found). Evaluated in `NCT03850574` (`n=240`, APTIVATE/TUSCANY) at continuous daily oral doses (`120 mg` QD monotherapy expansion; `80 mg` QD + venetoclax; `40 mg` QD + venetoclax + azacitidine).
- **PK Gaps & Physicochemical Liabilities**: **Quantitative human `Cmax`, `%F`, `t1/2`, `fu`, and CSF/BBB PK were not published** in retrieved EuropePMC abstracts or ClinicalTrials.gov (`NCT03850574` has no posted results yet). Violates two Lipinski rules (**`MW 501.08`, `ALogP 6.39`, `2` Ro5 violations**, `PSA 68.87 Å²`, `HBD 3`, **`QED 0.29`**), predicting low solubility and high plasma protein binding.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL5314420`)**: `max_phase=2.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `MW 501.08`, `ALogP 6.39`, `PSA 68.87`, `2` Ro5 violations, `QED 0.29`.
- **Targets vs. ROCK2**: Flagged `known_primary_target` **FLT3 (`CHEMBL1974`, `IC50 = 1.1 nM`, `pChEMBL = 8.96`)**. `PMID:39665627` (`PMC11725774`) confirms **`IC50 = 1.1 nM` (WT FLT3), `1.8 nM` (FLT3-ITD), `1.0 nM` (FLT3 D835Y)**, `Kd = 0.2–1.3 nM`, plus low-nM inhibition of **SYK, mutant KIT, JAK1/2, RSK2, and TAK1–TAB1** and suppression of **STAT5, MEK/ERK, AKT/mTOR, and anti-apoptotic MCL1** (`GI50 = 1.3–5.2 nM` in AML lines). Zero experimental `ROCK2` bioactivity in ChEMBL; docking `-10.787 kcal/mol` (`md_verdict: null`).
- **Safety Blockers**: Pro-apoptotic multikinase AML cytotoxicity (`1–5 nM` `GI50`, `MCL1` suppression, `FLT3/SYK/JAK1-2` blockade) causes myelosuppression/cytopenias incompatible with chronic geroprotective dosing, compounded by `2` Ro5 violations (`ALogP 6.39`, `QED 0.29`) and absent human PK.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `1` active Phase 1/2 AML trial (`NCT03850574`), `0` in aging-filtered searches; zero `ROCK2` endpoints.
- **Conclusion**: Cytotoxic `1.0–1.8 nM` FLT3/SYK/JAK/MCL1 AML multikinase blockade, `2` Ro5 violations (`ALogP 6.39`, `QED 0.29`), and unpublished human PK impose `PK_SAFETY_BLOCK`.