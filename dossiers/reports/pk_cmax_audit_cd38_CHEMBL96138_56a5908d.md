<!-- task_key=pk_cmax_audit:cd38_CHEMBL96138 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL96138` -> `cd38` (`cd38_CHEMBL96138`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Status & Absence of Human PK Evidence
- **Catalog / Preclinical Identity**: `CHEMBL96138` (`PubChem CID 44327616` / `136110895`, `N-[1-[(4-methylphenyl)methylamino]-3-[(4-methylphenyl)methylimino]isoindol-5-yl]acetamide`, `InChIKey LHOJPONVWDSHCT-UHFFFAOYSA-N`) is a preclinical diiminoisoindoline (`max_phase=None`, `oral=false`).
- **ClinicalTrials.gov, OpenFDA & EuropePMC**: ClinicalTrials.gov v2 returned `0` studies, OpenFDA returned `404 Not Found`, and EuropePMC ID/InChIKey search returned `0` hits (`1` ChEMBL paper `PMID:11597407`).
- **Human PK Parameters**: `0` human trials, `0` oral `%F`, `0` human `Cmax`, `0` `fu`, and `0` `t1/2` data.

## 2. RDKit Physicochemical & Structural Alert Profile
- **RDKit Descriptors**: `MW 410.52`, `ALogP 4.76`, `TPSA 65.85 Å²`, `HBD 2`, `HBA 3`, `RotB 5`, `0` Ro5 violations, `QED 0.6369`, `Fsp3 0.192`.
- **Structural Alerts**: `PAINS = 0`, but carries hydrolytically/electrophilically reactive **`BRENK: ["imine_1"]`** and **`CHEMBL_Dundee: ["imine"]`** structural alerts.

## 3. ChEMBL Bioactivity & Safety Blocker Rationale
- **ChEMBL (`CHEMBL96138`)**: `1` direct record (`doc=CHEMBL1133826`, `PMID:11597407`): weak inhibition of human **C3a anaphylatoxin chemotactic receptor (`CHEMBL4761`)** in neutrophils (`IC50 = 32,000.0 nM`, `pChEMBL = 4.50`). Zero `CD38` or `hERG` data (docking `-10.754 kcal/mol`).
- **Audit Conclusion**: Reactive `BRENK imine_1` / `Dundee imine` structural liability on a poorly characterized diiminoisoindoline with `0` human PK/CD38 data triggers `PK_SAFETY_BLOCK`.