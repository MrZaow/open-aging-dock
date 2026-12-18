## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `MK-0767` (`CHEMBL4297404`, ChEMBL `CHEMBL4297404`, PubChem CID `56842109`, CAS `934017-32-0`)
- **Atlas Metrics**: Phase `Phase 3`, Consensus Docking `-9.87 kcal/mol`, QED `0.7469`, GPU MD `MARGINAL_BINDER` (`3x100 ps`, `mean RMSD = 4.215 A`, `100.0%` persistence).

## Verified ChEMBL Pharmacology & Safety
- **Indications / Mechanisms**: `inds=['Metabolic Syndrome', 'Diabetes Mellitus', 'Diabetes Mellitus, Type 2']`, `mechs=[['Peroxisome proliferator-activated receptor gamma agonist', 'CHEMBL235'], ['Peroxisome proliferator-activated receptor alpha agonist', 'CHEMBL239']]`, `hERG=[]`, `acts=[]`
- **Evidence**: Dual PPAR-alpha/gamma agonist discontinued in Phase 3 due to rodent urothelial tumors, plus severe `4.215 A` MD unbinding drift.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Terminated Phase 3 dual PPAR alpha/gamma agonist (MK-0767) halted for urothelial carcinogenicity + MARGINAL_BINDER (4.215 A).