<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL102336 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL102336` -> `15PGDH` (`15pgdh_CHEMBL102336`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Regulatory Status, Dosing, and Human PK
- **Development & Registry Status**: Preclinical catalog molecule (`CHEMBL102336`, CAS `151826-05-0`, PubChem `CID 10244533`, InChIKey `SZOHGQLRLIZQHC-UHFFFAOYSA-N`); `max_phase=None`, `oral=False`, `parenteral=False`, `black_box_warning=0`, `withdrawn_flag=False`.
- **Human PK & Trials**: ClinicalTrials.gov v2 returned `0` studies (`CHEMBL102336` and `151826-05-0`); OpenFDA drug label/Drugs@FDA returned `404` (not found); EuropePMC returned `0` hits for `CHEMBL102336`/InChIKey and `1` medicinal-chemistry SAR hit for CAS `151826-05-0` (`PMID:33847044`). **Human dosing, oral `%F`, total/unbound plasma `Cmax`, `fu`, `t1/2`, and CSF/BBB PK are `0` (completely unpublished)**.

## 2. RDKit Properties, ChEMBL Bioactivities, and Safety
- **RDKit Physicochemistry (`C17H12O3`)**: `MW 264.28`, `ALogP 3.91`, `TPSA 57.53 A2`, `HBD 2`, `HBA 2`, `RotB 2`, `0` Ro5 violations, `QED 0.7374`, `PAINS=[]`, `Brenk=[]`.
- **ChEMBL Bioactivities (`2` records)**: Weak inhibition of human `ACMSD` (`CHEMBL4105941`, `IC50 = 8,830.0 nM`, `pChEMBL = 5.05`, `PMID:33369426`, 2021) and inactive against human `Tyrosine-protein kinase Lck` (`CHEMBL258`, `IC50 > 200,000.0 nM`, `PMID:8411019`, 1993). `0` mechanisms, `0` indications, `0` drug warnings, and `0` experimental `15-PGDH` bioactivities (docking `-10.069 kcal/mol` only).
- **Structural Alerts & Safety**: `0` PAINS alerts and `0` Brenk alerts in RDKit; no potent cytotoxic, hERG, or covalent/reactive alert identified.

## 3. Audit Conclusion
Clean physicochemical profile (`MW 264.28`, `ALogP 3.91`, `TPSA 57.53 A2`, `QED 0.7374`, `0` Ro5/PAINS/Brenk), but complete absence of human PK (`%F`, `Cmax`, `fu`), clinical trials, and `15-PGDH` activity establishes `PK_LOW_EXPOSURE`.