<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02952 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — Naltriben (`nlrp3_BROAD_02952`)

### 1. Verdict & Rationale
**Verdict: `PK_LOW_EXPOSURE`**
Naltriben (`CHEMBL100940`) is a preclinical benzofuran morphinan derivative (`CT=0`, `OpenFDA=0`) lacking any human PK (`Cmax`, `AUC`, `t1/2`). Despite `STABLE_BINDER` MD on NLRP3 (`-9.458 kcal/mol`, `RMSD 1.545 Å`), zero human exposure data exist and picomolar delta-opioid (`DOR`) antagonism plus TRPM7 activation preclude selective micromolar NLRP3 targeting.

### 2. Live API Evidence
- **ChEMBL (`CHEMBL100940`)**: `NALTRIBEN`, `MW 415.49`, `ALogP 3.84`, `PSA 66.07 Å²`, `HBD 2`, `HBA 5`, `Ro5=0`. Potencies (`CHEMBL1125706`, `PMID:1648136`; `CHEMBL1125701`, `PMID:1851846`): **`Delta-opioid receptor Ki = 0.013 nM`** (`[3H]DADLE Ki = 0.13 nM`), `Mu-opioid Ki = 19.0–188 nM`, `Kappa-opioid Ki = 152–1542 nM`. Inactive in SARS-CoV-2 Vero/Caco-2 screens at `10 µM` (`CHEMBL4303101`). **0 NLRP3 assays**.
- **ClinicalTrials.gov v2**: `0` clinical studies.
- **EuropePMC**: Widely used as a **TRPM7 channel agonist** (`PMID:41645903`, `PMID:39756586`) and selective DOR antagonist; `PMID:39756586` (2025) tested `20 mg/kg` IP in mice for Nrf2/ischemia neuroprotection. No human plasma PK parameters exist.
- **OpenFDA**: 0 drug labels, 0 FAERS events.

### 3. Target Engagement & Safety Window
Absence of human PK, picomolar `DOR` blockade (`0.013 nM`), `Mu` cross-reactivity (`19 nM`), and TRPM7 Ca2+/Zn2+ channel opening prevent achieving a clean human NLRP3 therapeutic window.