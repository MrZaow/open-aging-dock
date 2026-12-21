<!-- task_key=pk_cmax_audit:rock2_CHEMBL5095245 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Nesuparib -> ROCK2 (`rock2_CHEMBL5095245`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Oncology Regimens, and Human PK Gaps
- **Clinical Regimen**: Investigational oral dual PARP1/2 and tankyrase 1/2 inhibitor (`JPI-547`, `NOV140201`, `CHEMBL5095245`, `max_phase=2.0`, OpenFDA label not found). Evaluated across `6` oncology trials (`NCT04335604` Phase 1, `NCT05475184` ovarian, `NCT06502743` PENELOPE endometrial, `NCT05257993` pancreatic, `NCT07364422` gastric, `NCT07570186` healthy-male food/ethnicity PK) at **`100–150 mg` PO QD** (continuous 28-day cycles or `5 days on / 2 days off`; `PMID:41514313`).
- **Human PK Gaps**: Quantitative human `Cmax` (total/unbound), `%F`, `t1/2`, and `PPB`/`fu` are **not published** in retrieved EuropePMC abstracts or ClinicalTrials.gov records (`NCT07570186` not yet recruiting).
- **BBB Profile**: `MW 400.49`, `ALogP 2.48`, `PSA 88.05 Å²`, `HBD 2`, `0` Ro5 violations (`QED 0.70`); zero human CNS/CSF PK data.

## 2. ChEMBL Potency and Cytotoxic Safety Blockers
- **Targets vs. ROCK2**: Nanomolar inhibitor of **ACK1 (`CHEMBL4599`, `IC50 = 1.48 nM`, `pChEMBL = 8.83`)**, **PARP1 (`CHEMBL3105`, `IC50 = 2.35 nM`, `pChEMBL = 8.63`; `~10-fold` more potent than olaparib, `PMID:40959288`)**, and **TNK1 (`CHEMBL5334`, `IC50 = 5.07 nM`)**, plus tankyrase 1/2 (`PMID:42092176`, `PMID:42286682`). Zero experimental `ROCK2` bioactivity in ChEMBL; docking `-10.454 kcal/mol`.
- **Safety Blockers**: Induces potent **PARP1 chromatin trapping, G2/M cell-cycle arrest, DNA double-strand breaks, and apoptosis** (`PMID:40959288`), carrying PARP-class **hematologic myelosuppression** (`PMID:41395847`) and **Wnt/β-catenin tankyrase toxicity** to healthy proliferating tissues (`PMID:39065798`), reflected by `5-days-on/2-days-off` intermittent schedules (`NCT05257993`) and `<33% DLT` safety run-ins (`PMID:41514313`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `6` oncology trials under `JPI-547` (`2` under `nesuparib`; `0` aging trials).
- **Conclusion**: Cytotoxic `2.35 nM` PARP1 trapping + tankyrase/Wnt inhibition + `1.48 nM` ACK1 blockade (with unpublished human PK and zero ROCK2 potency) enforces `PK_SAFETY_BLOCK`.