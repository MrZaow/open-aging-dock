<!-- task_key=pk_cmax_audit:cd38_BROAD_01742 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — exo-IWR-1 (`cd38_BROAD_01742`)

### 1. Verdict & Rationale
**Verdict: `PK_LOW_EXPOSURE`**
`exo-IWR-1` (`CHEMBL2016633` monomeric match; note `CHEMBL5308386` MW 818.89 is a conjugate sharing the synonym) is a preclinical tankyrase/Wnt probe (`CT=0`, `OpenFDA=0`) with **zero human PK**. In addition to potent tankyrase/Wnt pathway suppression (`63–170 nM`), the IWR-1 scaffold is reported to be **extremely unstable in plasma** (`PMID:36080214`), precluding durable systemic CD38 coverage despite `STABLE_BINDER` MD (`-11.046 kcal/mol`, `RMSD 1.92 Å`).

### 2. Live API Evidence
- **ChEMBL (`CHEMBL2016633`)**: `MW 409.45`, `ALogP 3.80`, `PSA 79.37 Å²`, `HBD 1`, `HBA 4`, `Ro5=0`. Potencies (`CHEMBL2016557`, `PMID:22260203`): `TNKS2 IC50 = 63.0 nM`, `TNKS1 IC50 = 170.0 nM`, `Wnt-3a IC50 = 77.0 nM`, `HEK-293T cAMP IC50 = 8100 nM`. **0 CD38 assays**.
- **ClinicalTrials.gov v2**: `0` trials.
- **EuropePMC**: LC-MS/MS study of `IWR-1-endo` (`PMID:36080214`, 2022) explicitly documented that IWR-1 is **"extremely unstable in murine plasma"**, requiring immediate pH 1.5 acidification for bioanalysis. `PMID:29126913` and `PMID:39613494` confirm potent suppression of Wnt/β-catenin, cancer stem-cell survival, and Hippo/TGF-β stem-cell self-renewal; `PMID:29412166` notes drug-efflux blockade. No human PK exists.
- **OpenFDA**: 0 drug labels, 0 FAERS events.

### 3. Target Engagement & Safety Window
Severe plasma chemical/metabolic instability (`PMID:36080214`), absent human PK, and `63–170 nM` TNKS/Wnt suppression preclude reaching safe systemic CD38-inhibiting exposures.