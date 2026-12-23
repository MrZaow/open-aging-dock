<!-- task_key=pk_cmax_audit:cd38_CHEMBL108888 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL108888` -> `cd38` (`cd38_CHEMBL108888`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Status & Absence of Human PK Evidence
- **Catalog / Preclinical Identity**: `CHEMBL108888` (`PubChem CID 259098`, `NSC88634`, `N'-(2-fluorobenzoyl)naphthalene-2-carbohydrazide`, `InChIKey BHGKYYRQGUSTGE-UHFFFAOYSA-N`) is a preclinical diacylhydrazine (`max_phase=None`, `oral=false`).
- **ClinicalTrials.gov, OpenFDA & EuropePMC**: ClinicalTrials.gov v2 returned `0` studies, OpenFDA returned `404 Not Found`, and EuropePMC searches for `CHEMBL108888` and `NSC88634` returned `0` hits (`2` ChEMBL papers `PMID:9703465`, `PMID:20627564`).
- **Human PK Parameters**: `0` human dosing, `0` oral `%F`, `0` human `Cmax`, `0` `fu`, and `0` `t1/2` data.

## 2. RDKit Physicochemical & Structural Alert Profile
- **RDKit Descriptors**: `MW 308.31`, `ALogP 3.05`, `TPSA 58.20 Å²`, `HBD 2`, `HBA 2`, `RotB 2`, `0` Ro5 violations, `QED 0.7149`, `Fsp3 0.000`.
- **Structural Alerts**: `PAINS = 0`, but carries **7 reactive/toxic alerts across 5 catalogs**: `BRENK: ["Oxygen-nitrogen_single_bond"]`, `CHEMBL_Glaxo: ["R17 acylhydrazide"]`, `CHEMBL_Dundee: ["Oxygen-nitrogen single bond"]`, `CHEMBL_MLSMR: ["Hetero_hetero", "hydrazine", "acyl hydrazine"]`, and `CHEMBL_Inpharmatica: ["Filter20_hydrazine"]`.

## 3. ChEMBL Bioactivity & Safety Blocker Rationale
- **ChEMBL & PubChem (`CHEMBL108888` / `CID 259098`)**: Inhibits *P. falciparum* CDK7-homolog kinase **Pfmrk (`CHEMBL4090`) with `IC50 = 400.0 nM` (`pChEMBL = 6.40`, `PMID:20627564`)**; inactive on HIV-1 integrase (`CHEMBL3471`, `IC50 > 100,000 nM`, `PMID:9703465`) and NCI yeast screen (`AID 155–175`). Zero `CD38` or `hERG` data (docking `-10.784 kcal/mol`).
- **Audit Conclusion**: Multiple severe `Glaxo R17 acylhydrazide` / `Inpharmatica Filter20_hydrazine` / `BRENK` hepatotoxic-mutagenic alerts plus `400 nM` CDK-related kinase activity force `PK_SAFETY_BLOCK`.