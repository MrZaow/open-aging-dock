<!-- task_key=pk_cmax_audit:15pgdh_BROAD_01625 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — Entasobulin (`15pgdh_BROAD_01625`)

### 1. Verdict & Rationale
**Verdict: `PK_SAFETY_BLOCK`**
Entasobulin (`CHEMBL428957`) is a preclinical cytotoxic microtubule-targeting indole-glyoxylamide (`CT=0`, `OpenFDA=0`) with **no human PK data**. Although MD simulation against 15-PGDH scored `-10.068 kcal/mol` (`STABLE_BINDER`, `RMSD 1.166 Å`), its primary pharmacology is antimitotic cytotoxicity at **50 nM**, precluding chronic tissue-regenerative 15-PGDH therapy.

### 2. Live API Evidence
- **ChEMBL (`CHEMBL428957`)**: `MW 439.90`, `ALogP 5.71`, `PSA 63.99 Å²`, `HBD 1`, `HBA 4`, `Ro5=1`. Recorded bioactivity (`CHEMBL1144012`): `IC50 = 50.0 nM` (`pChEMBL 7.30`) cytotoxicity against multidrug-resistant human `HL60/TX1000` leukemia cells after 72 h MTT assay (`PMID:18308566`). **0 15-PGDH bioactivity records**.
- **ClinicalTrials.gov v2**: `0` clinical studies.
- **EuropePMC**: `PMID:18308566` (2008) establishes broad in vitro cytotoxicity across breast, colon, and uterine MDR tumor cell lines; `PMID:38408104` (2024) notes microtubule disruption synergizes with STING innate immune signaling. Zero human `Cmax`, `AUC`, or `t1/2` studies exist.
- **OpenFDA**: 0 drug labels, 0 FAERS events.

### 3. Target Engagement & Safety Window
High lipophilicity (`ALogP 5.71`), absent human exposure data, and `50 nM` antimitotic cytotoxicity (`PMID:18308566`) create a definitive cytotoxic safety block against 15-PGDH repurposing.