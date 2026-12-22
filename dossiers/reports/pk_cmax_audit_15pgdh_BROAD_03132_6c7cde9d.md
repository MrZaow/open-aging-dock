<!-- task_key=pk_cmax_audit:15pgdh_BROAD_03132 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — Ocaperidone (`15pgdh_BROAD_03132`)

### 1. Verdict & Rationale
**Verdict: `PK_LOW_EXPOSURE`**
Although input metadata labels ocaperidone (`R-79598`, `CHEMBL2104619`) as preclinical, ChEMBL records `max_phase=2.0` and EuropePMC (`PMID:23251349`) notes clinical schizophrenia evaluation with PET imaging. However, **zero human plasma PK parameters (`Cmax`, `AUC`, `t1/2`)** are available in ClinicalTrials.gov (`0` studies), OpenFDA (`0` labels), or EuropePMC abstracts, and sub-nanomolar D2/5-HT2/α1 receptor affinity limits tolerable free exposure.

### 2. Live API Evidence
- **ChEMBL (`CHEMBL2104619`)**: `OCAPERIDONE`, `max_phase=2.0`, `MW 420.49`, `ALogP 4.01`, `PSA 63.64 Å²`, `HBD 0`, `HBA 6`, `Ro5=0`. Only 5 SARS-CoV-2 screening entries (`IC50 > 20 µM`) are indexed in ChEMBL; **0 15-PGDH assays**.
- **ClinicalTrials.gov v2**: `0` indexed studies (`ocaperidone` / `R79598`).
- **EuropePMC**: `PMID:1372084` (1992) reports `Ki`: **5-HT2 `0.14 nM`**, **α1-adrenergic `0.46 nM`**, **dopamine D2 `0.75 nM`**, **histamine H1 `1.6 nM`**, **α2 `5.4 nM`**. `PMID:1370538` shows rat behavioral D2/5-HT2 blockade at `0.011–0.064 mg/kg`. `PMID:23251349` (2012) discusses QSP modeling of Phase 2 PANSS and EPS liability vs olanzapine. No human `Cmax` reported.
- **OpenFDA**: 0 drug labels, 0 FAERS events.

### 3. Target Engagement & Safety Window
Without verified human `Cmax` and with `md_verdict=null` on 15-PGDH (`-10.697 kcal/mol`), sub-nanomolar D2 (`0.75 nM`) and α1 (`0.46 nM`) antagonism causes EPS/orthostatic hypotension well before micromolar 15-PGDH target occupancy.