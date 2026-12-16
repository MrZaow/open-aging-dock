## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `LINRODOSTAT` (`CHEMBL4297598`, ChEMBL `CHEMBL4297598`, PubChem CID `121328278`, CAS `None`)
- **Atlas Metrics**: Phase `Phase 3`, Consensus Docking `-10.28 kcal/mol`, QED `0.5276`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 2.264 A`, `100.0%` persistence).

## Verified ChEMBL Pharmacology & Safety
- **Indications / Mechanisms**: `inds=['Melanoma', 'Carcinoma, Non-Small-Cell Lung', 'Head and Neck Neoplasms', 'Carcinoma, Hepatocellular']`, `mechs=[['Indoleamine 2,3-dioxygenase inhibitor', 'CHEMBL4685']]`, `hERG=[]`, `acts=[['Indoleamine 2,3-dioxygenase 1', 'IC50', '=', '1.7'], ['Indoleamine 2,3-dioxygenase 1', 'IC50', '=', '0.5']]`
- **Evidence**: Potent IDO1 inhibitor (IC50=0.5-1.7 nM) tested across melanoma, NSCLC, GBM, HNSCC, and HCC.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Irreversible oncology IDO1 checkpoint inhibitor (Linrodostat, IC50=0.5-1.7 nM) carrying autoimmune, hepatitis, and methemoglobinemia risks.