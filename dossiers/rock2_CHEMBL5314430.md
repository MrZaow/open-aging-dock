## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `TINENGOTINIB` (`CHEMBL5314430`, ChEMBL `CHEMBL5314430`, PubChem CID `None`, CAS `None`)
- **Atlas Metrics**: Phase `Phase 3`, Consensus Docking `-10.109 kcal/mol`, QED `0.5399`, GPU MD `MARGINAL_BINDER` (`3x100 ps`, `mean RMSD = 3.361 A`, `100.0%` persistence).

## Verified ChEMBL Pharmacology & Safety
- **Indications / Mechanisms**: `inds=['Cholangiocarcinoma', 'Neoplasms', 'Prostatic Neoplasms, Castration-Resistant']`, `mechs=[]`, `hERG=[]`, `acts=[]`
- **Evidence**: Antineoplastic multi-kinase drug in advanced solid tumors; also failed <3.0 A MD gate (`3.361 A` MARGINAL_BINDER).

## Verdict
**REJECTED_CLINICAL_SAFETY**: Oncology multi-kinase inhibitor (Tinengotinib) for cholangiocarcinoma/CRPC + MARGINAL_BINDER MD drift (3.361 A).