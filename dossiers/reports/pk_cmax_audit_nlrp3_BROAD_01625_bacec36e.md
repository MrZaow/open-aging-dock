<!-- task_key=pk_cmax_audit:nlrp3_BROAD_01625 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — Entasobulin (`nlrp3_BROAD_01625`)

### 1. Verdict & Rationale
**Verdict: `PK_SAFETY_BLOCK`**
Entasobulin (`CHEMBL428957`) is an unapproved preclinical antimitotic cytotoxic agent (`CT=0`, `OpenFDA=0`) with **no human PK data** and unverified NLRP3 MD stability (`consensus -10.19 kcal/mol`, `md_verdict=null`). Its **50 nM cytotoxicity** (`PMID:18308566`) and microtubule-disrupting innate immune perturbation (`PMID:38408104`) rule out chronic anti-inflammatory NLRP3 use.

### 2. Live API Evidence
- **ChEMBL (`CHEMBL428957`)**: `MW 439.90`, `ALogP 5.71`, `PSA 63.99 Å²`, `HBD 1`, `HBA 4`, `Ro5=1`. Bioactivity (`CHEMBL1144012`): `IC50 = 50.0 nM` (`pChEMBL 7.30`) cytotoxicity against multidrug-resistant human `HL60/TX1000` cells at 72 h (`PMID:18308566`). **0 NLRP3 assays**.
- **ClinicalTrials.gov v2**: `0` clinical studies.
- **EuropePMC**: `PMID:18308566` demonstrates broad-spectrum in vitro anticancer cytotoxicity across MDR tumor panels; `PMID:38408104` highlights STING/IFN innate immune activation by microtubule-destabilizing agents. No human `Cmax`, `AUC`, or `t1/2` exists.
- **OpenFDA**: 0 drug labels, 0 FAERS events.

### 3. Target Engagement & Safety Window
Potent `50 nM` cytotoxicity, absent human PK, high lipophilicity (`ALogP 5.71`), and microtubule disruption (`PMID:38408104`) impose an absolute safety block for chronic NLRP3 inflammasome modulation.