<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL120127 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL120127` -> `15pgdh` (`15pgdh_CHEMBL120127`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Absence of Human PK Evidence
- **Catalog / Preclinical Identity**: `CHEMBL120127` (`PubChem CID 9881023`, `[4-(2,4-difluoroanilino)phenyl]-(2-methoxyphenyl)methanone`, `InChIKey SAXDWMMIOQQHIG-UHFFFAOYSA-N`) is a preclinical p38alpha SAR screening benzophenone (`max_phase=None`, `oral=false`, `parenteral=false`).
- **ClinicalTrials.gov, OpenFDA & EuropePMC**: ClinicalTrials.gov v2 returned `0` studies, OpenFDA returned `404 Not Found`, and EuropePMC ID/InChIKey search returned `0` hits (`1` ChEMBL paper `PMID:15177483`).
- **Human PK Parameters**: `0` human trials, `0` oral `%F`, `0` human `Cmax`, `0` `fu`, and `0` `t1/2` data.

## 2. RDKit Physicochemical & Structural Alert Profile
- **RDKit Descriptors**: `MW 339.34`, `ALogP 4.95`, `TPSA 38.33 Å²`, `HBD 1`, `HBA 3`, `RotB 5`, `0` Ro5 violations, `QED 0.6687`, `Fsp3 0.050`.
- **Structural Alerts**: `PAINS = 0`, `BRENK = 0`, `CHEMBL_Dundee = 0`, `CHEMBL_Glaxo = 0`; only `CHEMBL_MLSMR: ["Ketone"]`.

## 3. ChEMBL Bioactivity & Off-Target Assessment
- **ChEMBL (`CHEMBL120127`)**: `2` records (`doc=CHEMBL1147484`, `PMID:15177483`): weak murine **p38alpha MAPK (`CHEMBL2336`) `IC50 = 38,000.0 nM` (`pChEMBL = 4.42`)** and **`0.0%` inhibition of LPS-induced TNF-alpha release** in mice (`CHEMBL375`) upon oral administration. Zero `15-PGDH` or `hERG` data (docking `-10.814 kcal/mol`).
- **Audit Conclusion**: High-lipophilicity (`ALogP 4.95`) preclinical benzophenone with `0` human PK/Cmax/fu/%F and only weak `38 µM` p38alpha off-target activity dictates `PK_LOW_EXPOSURE`.