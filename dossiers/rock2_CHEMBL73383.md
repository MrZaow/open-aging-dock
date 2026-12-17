## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `LODIPERONE` (`CHEMBL73383`, ChEMBL `CHEMBL73383`, PubChem CID `161849`, CAS `72444-63-4`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-9.975 kcal/mol`, QED `0.6426`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 2.468 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=[]`, `mechs=[]`, `hERG=[]`, `acts=[['Dopamine receptor', 'IC50', '=', '68.0']]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL/USAN (`CHEMBL73383`, `CAS 72444-63-4`, `CID 161849`) classifies **Lodiperone** as `antianxiety agents/neuroleptics (4'-fluoro-4-piperidinobutyrophenone derivatives)` with `Dopamine receptor IC50 = 68.0 nM`. Typical butyrophenone neuroleptic class carries extrapyramidal symptoms, tardive dyskinesia, hypotension, sedation, and QT/hERG cardiotoxicity.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Butyrophenone neuroleptic dopamine antagonist (Lodiperone, Dopamine R IC50=68 nM, CAS 72444-63-4) carrying EPS, sedation & QT/hERG class liability.