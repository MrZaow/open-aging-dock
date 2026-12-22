<!-- task_key=pk_cmax_audit:cd38_BROAD_02902 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — MRS-1220 (`cd38_BROAD_02902`)

### 1. Verdict & Rationale
**Verdict: `PK_LOW_EXPOSURE`**
MRS-1220 (`CHEMBL88147`) is a classical preclinical triazoloquinazoline adenosine A3 receptor (`ADORA3`) tool antagonist (`CT=0`, `OpenFDA=0`) with **no human PK data**. While MD docking on CD38 scored `-10.992 kcal/mol` (`STABLE_BINDER`, `RMSD 2.561 Å`), there is no evidence of attainable human plasma `Cmax` or selectivity over sub-nanomolar adenosine receptor blockade.

### 2. Live API Evidence
- **ChEMBL (`CHEMBL88147`)**: `MW 403.83`, `ALogP 4.37`, `PSA 85.32 Å²`, `HBD 1`, `HBA 6`, `Ro5=0`. Potencies: human `ADORA3 Kd = 0.0776–0.0977 nM`, `IC50 = 0.0977 nM` (`CHEMBL5108055`), `Ki = 0.115 nM` (`CHEMBL5131549`), `Ki = 0.59–0.65 nM` (`CHEMBL2177029`, `PMID:8863790`); `rat A1 Ki = 52.7–305 nM` (`PMID:9667972`, `PMID:9258367`). Non-cytotoxic in `HEK-293T`/`U2OS` viability screens (`CHEMBL4689842`) and Vero/Caco-2 screens (`CHEMBL4303101`). **0 CD38 assays**.
- **ClinicalTrials.gov v2**: `0` trials.
- **EuropePMC**: Extensive in vitro/preclinical GPCR pharmacology (`PMID:8863790`, `PMID:9667972`, `PMID:33247159`, `PMID:42959995`), with zero human PK (`Cmax`, `AUC`, `t1/2`) studies.
- **OpenFDA**: 0 drug labels, 0 FAERS events.

### 3. Target Engagement & Safety Window
Complete absence of human PK combined with picomolar/sub-nanomolar `ADORA3` antagonism (`0.08–0.65 nM`) prevents achieving selective systemic CD38 exposure in humans.