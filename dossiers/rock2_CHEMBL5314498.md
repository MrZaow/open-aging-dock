## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `ZONGERTINIB` (`CHEMBL5314498`, ChEMBL `CHEMBL5314498`, PubChem CID `160283094`, CAS `2728667-27-2`)
- **Atlas Metrics**: Phase `Phase 3`, Consensus Docking `-10.35 kcal/mol`, QED `0.2915`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 2.475 A`, `100.0%` persistence).

## Verified ChEMBL Pharmacology & Safety
- **Indications / Mechanisms**: `inds=['Neoplasms']`, `mechs=[]`, `hERG=[]`, `acts=[['Receptor tyrosine-protein kinase erbB-2', 'IC50', '=', '13.0'], ['Epidermal growth factor receptor', 'IC50', '=', '579.0']]`
- **Evidence**: Antineoplastic HER2 TKI (`ERBB2 IC50=13.0 nM`) with poor QED (0.2915) for malignancy indications.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Oncology HER2/ERBB2 tyrosine kinase inhibitor (Zongertinib, ERBB2 IC50=13 nM, EGFR=579 nM, QED 0.2915).