## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `QUILOSTIGMINE` (`CHEMBL1243298`, ChEMBL `CHEMBL1243298`, PubChem CID `132228`, CAS `None`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.229 kcal/mol`, QED `0.7606`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 1.389 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Evidence**: ChEMBL (`CHEMBL1243298`, `CID 132228`, `ALogP = 3.61`, `Ro5 = 0`, `PSA = 36.02 A^2`, `bbw=0`, `wd=False`) documents **Quilostigmine** (`NXX-066`, `HP-290`), a physostigmine-class `Acetylcholinesterase` inhibitor (`IC50 = 148.0 nM`) that also inhibits `Bile salt export pump` (`BSEP IC50 < 10000.0 nM`, cholestatic DILI flag). Discontinued after Phase 2 Alzheimer's trials; lacks `ROCK2` (`CHEMBL2973`) IC50 and `hERG` (`CHEMBL240`) patch-clamp data.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Discontinued Phase 2 Alzheimer's AChE inhibitor (Quilostigmine / NXX-066, AChE IC50=148 nM, BSEP IC50<10 uM, QED=0.7606) — lacks ROCK2 IC50 & hERG.