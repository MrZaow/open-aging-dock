## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `FILIBUVIR` (`CHEMBL490672`, ChEMBL `CHEMBL490672`, PubChem CID `54708673`, CAS `877130-28-4`)
- **Atlas Metrics**: Phase `Phase 3`, Consensus Docking `-10.223 kcal/mol`, QED `0.4255`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 1.5 A`, `100.0%` persistence).

## Verified ChEMBL Pharmacology & Safety
- **Indications / Mechanisms**: `inds=['Hepatitis C', 'Hepatitis C, Chronic']`, `mechs=[['RNA-directed RNA polymerase inhibitor', 'CHEMBL4296320']]`, `hERG=[]`, `acts=[['Cytochrome P450 2D6', 'IC50', '>', '30000.0'], ['Unchecked', 'IC50', '=', '7.0'], ['Hepatitis C virus', 'EC50', '=', '41.0']]`
- **Evidence**: Annotated HCV RNA polymerase inhibitor (EC50=41 nM; Unchecked IC50=7.0 nM), discontinued in Phase 3.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Discontinued Phase 3 HCV RdRp antiviral (Filibuvir, EC50=41 nM, CYP2D6>30 uM, QED 0.4255) with clinical development halt.