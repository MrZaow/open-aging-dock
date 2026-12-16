## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `LEROCICLIB` (`CHEMBL3904602`, ChEMBL `CHEMBL3904602`, PubChem CID `86269224`, CAS `1628256-23-4`)
- **Atlas Metrics**: Phase `Phase 3`, Consensus Docking `-10.101 kcal/mol`, QED `0.598`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 1.431 A`, `100.0%` persistence).

## Verified ChEMBL Pharmacology & Safety
- **Indications / Mechanisms**: `inds=['Carcinoma, Non-Small-Cell Lung', 'Carcinoma, Ductal', 'Breast Neoplasms', 'Endometrial Neoplasms']`, `mechs=[]`, `hERG=[]`, `acts=[['Cyclin-dependent kinase 4/cyclin D1', 'IC50', '=', '1.0'], ['Cyclin-dependent kinase 2', 'IC50', '=', '3580.0'], ['Cyclin-dependent kinase 2', 'IC50', '=', '1510.0']]`
- **Evidence**: Inhibits CDK4/cyclin D1 (IC50=1.0 nM; CDK2 1510-3580 nM) across NSCLC and breast cancer trials.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Oncology CDK4 inhibitor (Lerociclib, CDK4/D1 IC50=1.0 nM; NSCLC/Breast Neoplasms) causing myelosuppression and cell-cycle arrest.