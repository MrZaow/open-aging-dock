<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL4436070 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL4436070` -> `15pgdh` (`15pgdh_CHEMBL4436070`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Absence of Human PK Evidence
- **Catalog / Preclinical Identity**: `CHEMBL4436070` (`PubChem CID 2324749`, `3-[[2-chloro-5-(trifluoromethyl)phenyl]sulfamoyl]-N-(1,2,4-triazol-4-yl)benzamide`, `InChIKey LQPCKWAFVFOZSV-UHFFFAOYSA-N`) is a preclinical catalog screening compound (`max_phase=None`, `oral=false`, `parenteral=false`, `black_box_warning=0`, `withdrawn_flag=false`).
- **ClinicalTrials.gov, OpenFDA & EuropePMC**: ClinicalTrials.gov v2 returned `0` studies, OpenFDA returned `404 Not Found`, and EuropePMC ID/InChIKey search returned `0` hits (`1` ChEMBL source paper `PMID:31235261`).
- **Human PK Parameters**: `0` human dosing, `0` oral `%F`, `0` total or unbound human `Cmax`, `0` `fu`/PPB, `0` `t1/2`, and `0` CSF/tissue PK data exist.

## 2. RDKit Physicochemical & Structural Alert Profile
- **RDKit Descriptors**: `MW 445.81`, `ALogP 3.14`, `TPSA 105.98 Å²`, `HBD 2`, `HBA 5`, `RotB 5`, `0` Ro5 violations, `QED 0.6273`, `Fsp3 0.062`.
- **Structural Alerts**: `PAINS = 0`, `BRENK = 0`, `CHEMBL_Glaxo = 0`, `CHEMBL_Dundee = 0`; carries `CHEMBL_MLSMR: Hetero_hetero` (N-aminotriazole N-N bond) and `CHEMBL_LINT: high halogen content (>3)` (`1 Cl + 3 F`).

## 3. ChEMBL Bioactivity & Off-Target Assessment
- **ChEMBL (`CHEMBL4436070`)**: `1` bioactivity record (`doc=CHEMBL4387763`, `PMID:31235261`) showing weak human **Mcl-1 (`CHEMBL4361`)** fluorescence-polarization inhibition (`IC50 = 19,000.0 nM`, `pChEMBL = 4.72`). Zero `15-PGDH`, `hERG`, or cytotoxicity assays exist (docking `-10.851 kcal/mol`).
- **Audit Conclusion**: Preclinical catalog molecule with `0` human PK/Cmax/fu/%F data and no potent cytotoxic/off-target/hERG/BRENK block mandates `PK_LOW_EXPOSURE`.