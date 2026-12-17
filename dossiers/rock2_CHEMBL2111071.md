## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `SEPERIDOL` (`CHEMBL2111071`, ChEMBL `CHEMBL2111071`, PubChem CID `25293`, CAS `10457-91-7`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-9.948 kcal/mol`, QED `0.4768`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 2.202 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=[]`, `mechs=[]`, `hERG=[]`, `acts=[]`, `ROCK2_lit_hits=0`
- **Evidence**: PubChem/ChEMBL (`CHEMBL2111071`, `CAS 10457-91-7`, `CID 25293`, `ALogP = 5.44`, `Ro5=1`, `PSA 40.54 A^2`) identifies **Seperidol** (`R-9298`) as a classic `4'-fluoro-4-piperidinobutyrophenone` typical neuroleptic (haloperidol/spiperone analog) acting as a potent dopamine receptor antagonist. Unacceptable EPS, neuroleptic malignant syndrome, prolactinemia, and QT/hERG proarrhythmic class risk.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Butyrophenone neuroleptic antipsychotic (Seperidol / R-9298, CAS 10457-91-7, ALogP=5.44, Ro5=1) carrying D2 EPS, tardive dyskinesia & QT/hERG liability.