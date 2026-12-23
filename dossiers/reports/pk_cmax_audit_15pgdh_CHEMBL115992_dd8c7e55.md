<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL115992 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL115992` -> `15pgdh` (`15pgdh_CHEMBL115992`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Absence of Human PK Evidence
- **Catalog / Preclinical Identity**: `CHEMBL115992` (`PubChem CID 44341369`, `N-[3-(1,3-benzodioxol-5-ylmethylamino)-4-methylphenyl]-3-cyclohexylpropanamide`, `InChIKey YJJAKDIICKGMCL-UHFFFAOYSA-N`) is a preclinical RPR102359-series LDL receptor upregulator (`max_phase=None`, `oral=false`).
- **ClinicalTrials.gov, OpenFDA & EuropePMC**: ClinicalTrials.gov v2 returned `0` studies, OpenFDA returned `404 Not Found`, and EuropePMC ID/InChIKey search returned `0` hits (`1` ChEMBL paper `PMID:8765518`).
- **Human PK Parameters**: `0` human dosing, `0` oral `%F`, `0` human `Cmax`, `0` `fu`, and `0` `t1/2` data.

## 2. RDKit Physicochemical & Structural Alert Profile
- **RDKit Descriptors**: `MW 394.52`, **`ALogP 5.63` (`1` Ro5 violation)**, `TPSA 59.59 Å²`, `HBD 2`, `HBA 4`, `RotB 7`, `QED 0.6384`, `Fsp3 0.458`.
- **Structural Alerts**: `0` alerts across all 11 RDKit FilterCatalogs (`PAINS = 0`, `BRENK = 0`).

## 3. ChEMBL Bioactivity & Off-Target Assessment
- **ChEMBL (`CHEMBL115992`)**: `2` records (`doc=CHEMBL1129612`, `PMID:8765518`, PubChem `AID 102351`): human **Low-density lipoprotein receptor (`CHEMBL3311`)** upregulation in HepG2 (`CHEMBL395`) **`EC50 = 600.0 nM` (`pChEMBL = 6.22`)** (`111.0%` at `3 µM`). Structural analog `CHEMBL120066` has weak murine `p38alpha IC50 = 11,000.0 nM` (`PMID:15177483`). Zero `15-PGDH`, cytotoxicity, or `hERG` data (docking `-10.792 kcal/mol`).
- **Audit Conclusion**: Excessive lipophilicity (`ALogP 5.63`, `1` Ro5 violation) predicting poor aqueous solubility/low `fu`, non-toxic LDLR assay profile (`0` RDKit alerts), and `0` human PK/Cmax/fu/%F data dictate `PK_LOW_EXPOSURE`.