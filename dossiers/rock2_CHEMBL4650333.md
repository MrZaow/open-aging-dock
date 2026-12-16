## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `SERALUTINIB` (`CHEMBL4650333`, ChEMBL `CHEMBL4650333`, PubChem CID `91663352`, CAS `1619931-27-9`)
- **Atlas Metrics**: Phase `Phase 3`, Consensus Docking `-10.284 kcal/mol`, QED `0.3618`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 2.408 A`, `100.0%` persistence).

## Verified ChEMBL Pharmacology & Safety
- **Indications / Mechanisms**: `inds=['Hypertension, Pulmonary', 'Hypertension, Pulmonary']`, `mechs=[['Stem cell growth factor receptor inhibitor', 'CHEMBL1936'], ['Platelet-derived growth factor receptor inhibitor', 'CHEMBL2095189'], ['Macrophage colony stimulating factor receptor inhibitor', 'CHEMBL1844']]`, `hERG=[]`, `acts=[]`
- **Evidence**: Blocks KIT, PDGFR, and CSF1R (`CHEMBL1936/2095189/1844`, QED 0.3618) for pulmonary hypertension via inhalation.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Inhaled multi-kinase KIT/PDGFR/CSF1R inhibitor (Seralutinib, QED 0.3618) with anti-proliferative RTK & non-oral pulmonary profile.