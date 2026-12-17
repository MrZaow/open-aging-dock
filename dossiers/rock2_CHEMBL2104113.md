## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `CINUPERONE` (`CHEMBL2104113`, ChEMBL `CHEMBL2104113`, PubChem CID `133832`, CAS `82117-51-9`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-9.987 kcal/mol`, QED `0.6046`, GPU MD `MARGINAL_BINDER` (`1x50 ps`, `mean RMSD = 3.407 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=[]`, `mechs=[]`, `hERG=[]`, `acts=[]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL/USAN (`CHEMBL2104113`, `CAS 82117-51-9`, `CID 133832`) classifies **Cinuperone** as `antianxiety agents/neuroleptics (4'-fluoro-4-piperidinobutyrophenone derivatives)`, combined with `MARGINAL_BINDER` MD drift (`3.407 A`). Classic butyrophenone neuroleptic EPS/sedation/QT/hERG class liability and poor ROCK2 pose retention.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Butyrophenone neuroleptic antipsychotic (Cinuperone, CAS 82117-51-9) carrying D2 CNS/EPS/QT class risk + MARGINAL_BINDER MD drift (3.407 A).