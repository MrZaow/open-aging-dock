## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `SERLOPITANT` (`CHEMBL447955`, ChEMBL `CHEMBL447955`, PubChem CID `23653789`, CAS `860642-69-9`)
- **Atlas Metrics**: Phase `Phase 3`, Consensus Docking `-9.88 kcal/mol`, QED `0.3547`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 2.52 A`, `100.0%` persistence).

## Verified ChEMBL Pharmacology & Safety
- **Indications / Mechanisms**: `inds=['Pruritus', 'Epidermolysis Bullosa']`, `mechs=[['Neurokinin 1 receptor antagonist', 'CHEMBL249']]`, `hERG=[]`, `acts=[['Substance-P receptor', 'IC50', '=', '0.06'], ['Substance-P receptor', 'IC50', '=', '9.5'], ['Substance-K receptor', 'Ki', '=', '2.4']]`
- **Evidence**: Ultrapotent substance-P NK1 receptor antagonist (IC50=0.06 nM) with low QED (0.3547).

## Verdict
**REJECTED_CLINICAL_SAFETY**: Picomolar NK1/NK2 antagonist (Serlopitant, NK1 IC50=0.06 nM, NK2 Ki=2.4 nM, QED 0.3547) failed in Phase 3 pruritus with poor QED.