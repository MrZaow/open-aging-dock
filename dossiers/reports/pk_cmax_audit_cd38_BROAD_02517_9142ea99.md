<!-- task_key=pk_cmax_audit:cd38_BROAD_02517 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — Lifirafenib (`cd38_BROAD_02517`)

### 1. Verdict & Rationale
**Verdict: `PK_SAFETY_BLOCK`**
Lifirafenib (`BGB-283`, `CHEMBL4209157`) is an investigational oncology type II pan-RAF/EGFR inhibitor (`max_phase=2.0`) rather than a chronic geroprotective candidate. Although it reached Phase 1/2 testing, human dosing is constrained by **dose-limiting reversible thrombocytopenia** at an MTD of **40 mg/day** and Grade ≥3 hypertension (**17.6%**) (`PMID:32182156`), alongside **500 nM HepG2 cytotoxicity** (`CHEMBL5303711`) and **MARGINAL_BINDER** instability on CD38 (`RMSD 3.957 Å`, consensus `-10.964 kcal/mol`).

### 2. Live API Evidence
- **ChEMBL (`CHEMBL4209157`)**: `MW 478.43`, `ALogP 5.30`, `PSA 89.13 Å²`, `HBD 2`, `HBA 5`, `Ro5=1`. Mechanism: B-raf inhibitor (`CHEMBL5145`). Potencies: `BRAF IC50 = 23.0 nM` (`PMID:28505447`, `CHEMBL4184146`), `8.8–53.0 nM` (`CHEMBL5726780`/`CHEMBL5727546`); `HepG2` CellTiter-Glo cytotoxicity `IC50 relative = 500.0 nM` (`CHEMBL5303711`). **0 CD38 assays** in ChEMBL.
- **ClinicalTrials.gov v2 (3 trials)**: `NCT02610361` (Phase 1 solid tumors, COMPLETED), `NCT03641586` (Phase 1 Chinese subjects, COMPLETED), `NCT03905148` (Phase 1 with mirdametinib, TERMINATED due to prespecified insufficient efficacy).
- **EuropePMC**: First-in-human Phase 1 (`PMID:32182156`, 2020) established `MTD = 40 mg/day` with DLT thrombocytopenia and nonhematologic toxicity, Grade ≥3 hypertension (17.6%), and fatigue (9.9%). LC-MS/MS human plasma PK assay reported (`PMID:31255416`), but unbound human Cmax was not extracted in abstract metadata. Preclinical dual RAF/EGFR profile in `PMID:26208524`.
- **OpenFDA**: 0 drug labels, 0 FAERS events (unapproved).

### 3. Target Engagement & Safety Window
On-target nanomolar RAF/EGFR blockade and `500 nM` hepatocyte cytotoxicity occur far below any unverified micromolar CD38 engagement (`LYS190_A`, `THR221_A`, `TRP189_A`), collapsing the therapeutic window for chronic aging indications.