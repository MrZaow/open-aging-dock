## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `POSENACAFTOR` (`CHEMBL4594274`, ChEMBL `CHEMBL4594274`, PubChem CID `129027688`, CAS `2095064-05-2`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-9.872 kcal/mol`, QED `0.3963`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 0.812 A`, `100.0%` persistence).

## Verified ChEMBL Pharmacology & Safety
- **Indications / Mechanisms**: `inds=['Cystic Fibrosis']`, `mechs=[]`, `hERG=[]`, `acts=[]`
- **Evidence**: Tightest `3x100 ps` MD stability in cohort (`0.812 A`), Cystic Fibrosis Phase 2 (`bbw=0`), but lacks ROCK2 IC50, hERG, and oral PK data (`QED 0.3963`).

## Verdict
**UNCERTAIN_NEEDS_DATA**: Phase 2 CFTR corrector (Posenacaftor/PTI-801, tightest STABLE_BINDER 0.812 A, bbw=0) with low QED (0.3963) needing ROCK2 IC50 & hERG data.