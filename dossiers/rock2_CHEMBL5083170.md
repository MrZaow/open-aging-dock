## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `INAXAPLIN` (`CHEMBL5083170`, ChEMBL `CHEMBL5083170`, PubChem CID `147289591`, CAS `2446816-88-0`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.448 kcal/mol`, QED `0.5126`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 1.072 A`, `100.0%` persistence).

## Verified ChEMBL Pharmacology & Safety
- **Indications / Mechanisms**: `inds=['Kidney Diseases', 'Glomerulosclerosis, Focal Segmental', 'Kidney Diseases']`, `mechs=[]`, `hERG=[]`, `acts=[['Apolipoprotein L1', 'IC50', '<', '250.0'], ['Trypanosoma brucei brucei', 'IC50', '<', '250.0']]`
- **Evidence**: Clinical FSGS kidney candidate (`APOL1 IC50 < 250 nM`, `bbw=0`) holding `1.072 A` MD stability; lacks ROCK2 IC50 and ChEMBL hERG.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Oral Phase 2/3 APOL1 inhibitor (Inaxaplin, APOL1 IC50<250 nM, QED 0.5126, STABLE_BINDER 1.072 A) needing ROCK2 IC50 & hERG data.