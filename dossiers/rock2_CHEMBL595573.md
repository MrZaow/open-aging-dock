## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `MK-0557` (`CHEMBL595573`, ChEMBL `CHEMBL595573`, PubChem CID `11491176`, CAS `328232-95-7`)
- **Atlas Metrics**: Phase `Phase 3`, Consensus Docking `-10.448 kcal/mol`, QED `0.6719`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 2.137 A`, `100.0%` persistence).

## Verified ChEMBL Pharmacology & Safety
- **Indications / Mechanisms**: `inds=['Obesity', 'Schizophrenia']`, `mechs=[['Neuropeptide Y receptor type 5 antagonist', 'CHEMBL4561']]`, `hERG=[]`, `acts=[['Neuropeptide Y receptor type 5', 'IC50', '=', '1.3'], ['Neuropeptide Y receptor type 5', 'IC50', '=', '2.1'], ['Neuropeptide Y receptor type 5', 'IC50', '=', '1.259']]`
- **Evidence**: Oral Phase 3 obesity candidate (`NPY5R IC50=1.259-2.1 nM`, `bbw=0`) holding 2.137 A MD stability on ROCK2; lacks ROCK2 IC50 and hERG data.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Phase 3 oral NPY5R antagonist (MK-0557, IC50=1.26-2.1 nM, QED 0.6719, STABLE_BINDER 2.137 A) needing ROCK2 IC50 & hERG/NPY5R counter-screen.