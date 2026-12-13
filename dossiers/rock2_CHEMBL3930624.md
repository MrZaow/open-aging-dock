## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `FLUZOPARIB` (`CHEMBL3930624`, ChEMBL `CHEMBL3930624`, PubChem CID `56649297`, CAS `1358715-18-0`)
- **Atlas Metrics**: Phase `Phase 3`, Consensus Docking `-11.188 kcal/mol`, QED `0.4628`, GPU MD `MARGINAL_BINDER` (`3x100 ps`, `mean RMSD = 3.384 A`, `100.0%` persistence).

## Verified ChEMBL Pharmacology & Safety
- **Indications / Mechanisms**: `inds=['Neoplasms', 'Pancreatic Neoplasms', 'Stomach Neoplasms', 'Breast Neoplasms']`, `mechs=[]`, `hERG=[]`, `acts=[['Poly [ADP-ribose] polymerase 1', 'IC50', '=', '10.2'], ['Poly [ADP-ribose] polymerase 1', 'IC50', '=', '1.46'], ['Poly [ADP-ribose] polymerase 1', 'IC50', '=', '1.46']]`
- **Evidence**: Potent PARP1 oncology inhibitor (IC50=1.46 nM) across ovarian/breast/pancreatic/gastric cancers with MDS/AML risk and `3.384 A` MD drift.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Oncology PARP1 inhibitor (Fluzoparib, IC50=1.46-10.2 nM) impairing DNA repair + MARGINAL_BINDER (3.384 A).