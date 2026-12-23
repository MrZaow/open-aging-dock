<!-- task_key=pk_cmax_audit:cd38_CHEMBL125516 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL125516` -> `cd38` (`cd38_CHEMBL125516`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Absence of Human PK Evidence
- **Catalog / Preclinical Identity**: `CHEMBL125516` (`PubChem CID 11727420`, `2-(6,8-dioxo-5,7-dihydrochromeno[3,2-d][1,3]benzodiazepin-12-yl)acetic acid`, `InChIKey ZXDDMTNDGOUJNL-UHFFFAOYSA-N`) is a preclinical synthetic derivative (`max_phase=None`, `oral=false`, `parenteral=false`).
- **ClinicalTrials.gov, OpenFDA & EuropePMC**: ClinicalTrials.gov v2 returned `0` studies, OpenFDA returned `404 Not Found`, and EuropePMC ID/InChIKey search returned `0` hits (`1` ChEMBL source paper `PMID:12930151`).
- **Human PK Parameters**: `0` human clinical dosing, `0` oral `%F`, `0` human `Cmax`, `0` `fu`, and `0` `t1/2` data.

## 2. RDKit Physicochemical & Structural Alert Profile
- **RDKit Descriptors**: `MW 336.30`, `ALogP 3.04`, `TPSA 108.64 Å²`, `HBD 3`, `HBA 4`, `RotB 2`, `0` Ro5 violations, `QED 0.6663`, `Fsp3 0.056`.
- **Structural Alerts**: `PAINS = 0`, `BRENK = 0`, `CHEMBL_Dundee = 0`, `CHEMBL_Glaxo = 0`, `CHEMBL_MLSMR = 0`; only `CHEMBL_Inpharmatica: ["Filter14_thio_oxopyrylium_salt"]` pattern flag.

## 3. ChEMBL Bioactivity & Off-Target Assessment
- **ChEMBL (`CHEMBL125516`)**: `2` records (`doc=CHEMBL1145072`, `PMID:12930151`): human **U-937 (`CHEMBL612794`) cytotoxicity `<10.0%` at `100 µM` (`10e-4 M`)** and intact U-937 **Aminopeptidase N (`CHEMBL1907`) inhibition `8.0%` at `1 mM` (`10e-3 M`)**. Zero `CD38` or `hERG` bioactivity exists (docking `-10.835 kcal/mol`).
- **Audit Conclusion**: Non-cytotoxic (`<10%` at `100 µM`), `PAINS=0`/`BRENK=0` catalog molecule lacking all human PK/Cmax/fu/%F data warrants `PK_LOW_EXPOSURE`.