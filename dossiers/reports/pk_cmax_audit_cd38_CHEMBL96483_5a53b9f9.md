<!-- task_key=pk_cmax_audit:cd38_CHEMBL96483 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL96483` -> `cd38` (`cd38_CHEMBL96483`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Absence of Human PK Evidence
- **Catalog / Preclinical Identity**: `CHEMBL96483` (`PubChem CID 44326552`, `1-(naphthalen-1-ylmethyl)-2,3,4,4a,9,9a-hexahydro-1H-pyrido[3,4-b]indole-6-carboxylic acid`, `InChIKey FPRFIUYLFZQUHW-UHFFFAOYSA-N`) is a preclinical tetrahydro-beta-carboline carboxylic acid (`max_phase=None`, `oral=false`).
- **ClinicalTrials.gov, OpenFDA & EuropePMC**: ClinicalTrials.gov v2 returned `0` studies, OpenFDA returned `404 Not Found`, and EuropePMC ID/InChIKey search returned `0` hits (`1` ChEMBL paper `PMID:8709108`).
- **Human PK Parameters**: `0` human dosing, `0` oral `%F`, `0` human `Cmax`, `0` `fu`, and `0` `t1/2` data.

## 2. RDKit Physicochemical & Structural Alert Profile
- **RDKit Descriptors**: `MW 358.44`, `ALogP 4.02`, `TPSA 61.36 Å²`, `HBD 3`, `HBA 3`, `RotB 3`, `0` Ro5 violations, `QED 0.6617`, `Fsp3 0.261`.
- **Structural Alerts**: `0` alerts across all 11 RDKit FilterCatalogs (`PAINS = 0`, `BRENK = 0`).

## 3. ChEMBL Bioactivity & Off-Target Assessment
- **ChEMBL (`CHEMBL96483`)**: `1` direct record (`doc=CHEMBL1129044`, `PMID:8709108`): rat stomach fundus **`5-HT2B` (`CHEMBL323`) `-Log KB < 7.5`** (`KB > 31.6 nM`, weak/upper-bounded, zero nM IC50/Ki). Zero `CD38`, cytotoxicity, or `hERG` data (docking `-10.766 kcal/mol`).
- **Audit Conclusion**: Clean RDKit alert profile (`0` alerts), absence of confirmed potent off-target/cytotoxicity/hERG data, and `0` human PK/Cmax/fu/%F data establish `PK_LOW_EXPOSURE`.