## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `DUOPERONE` (`CHEMBL2110736`, ChEMBL `CHEMBL2110736`, PubChem CID `43876`, CAS `62030-88-0`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.517 kcal/mol`, QED `0.2521`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 1.954 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=[]`, `mechs=[]`, `hERG=[]`, `acts=[]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL/USAN (`CHEMBL2110736`, `CAS 62030-88-0`, `CID 43876`) classifies **Duoperone** as a `4'-fluoro-4-piperidinobutyrophenone` + `trifluoromethyl-10H-phenothiazine` neuroleptic (`QED 0.2521`, `MW 514.59`, `ALogP = 7.43`, `num_ro5_violations = 2`, `PSA 23.55 A^2`). Dual phenothiazine/butyrophenone D2 antagonism carries EPS, tardive dyskinesia, sedation, hypotension, and QT/hERG cardiotoxicity alongside extreme lipophilicity.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Phenothiazine-butyrophenone hybrid antipsychotic (Duoperone, ALogP=7.43, Ro5=2, QED 0.2521) with severe D2/anticholinergic/QT class & PK liability.