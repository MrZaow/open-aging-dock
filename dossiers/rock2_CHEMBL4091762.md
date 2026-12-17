## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `CABAMIQUINE` (`CHEMBL4091762`, ChEMBL `CHEMBL4091762`, PubChem CID `71748268`, CAS `None`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-9.896 kcal/mol`, QED `0.5804`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 1.323 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Evidence**: ChEMBL (`CHEMBL4091762`, `CID 71748268`, `ALogP = 3.70`, `Ro5 = 0`, `PSA = 57.70 A^2`, `bbw=0`, `wd=False`) documents **Cabamiquine** for `Malaria` (`P. falciparum IC50 = 0.13-0.22 nM`, `EC50 = 0.3-1.0 nM`) with weak `hERG` inhibition (`IC50 = 16000.0 nM`) and wide mammalian cell margins (`L6 IC50 = 28470 nM`, `MRC5 EC50 = 24000 nM`). Lacks any `ROCK2` (`CHEMBL2973`) bioactivity data and human translation-factor off-target counter-screening.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Oral Phase 2 antimalarial P. falciparum eEF2 inhibitor (Cabamiquine, IC50=0.13-0.22 nM, hERG IC50=16 uM, QED=0.5804) — lacks ROCK2 IC50 & human eEF2 selectivity.