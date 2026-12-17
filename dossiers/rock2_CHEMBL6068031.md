## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `RISELCAFTOR` (`CHEMBL6068031`, ChEMBL `CHEMBL6068031`, PubChem CID `164571563`, CAS `None`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.117 kcal/mol`, QED `0.397`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 1.762 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Evidence**: ChEMBL (`CHEMBL6068031`, `CID 164571563`, `ALogP = 4.76`, `Ro5 = 1`, `PSA = 94.59 A^2`, `bbw=0`, `wd=False`) documents **Riselcaftor** as a `Cystic fibrosis transmembrane conductance regulator` (`CFTR`) modulator (`EC50 = 10.0 nM`) in Phase 2 for `Cystic Fibrosis`. Non-oncology mechanism, but QED (`0.397`) is low and it lacks `ROCK2` (`CHEMBL2973`) IC50 and `hERG` (`CHEMBL240`) patch-clamp data.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Oral Phase 2 CFTR modulator (Riselcaftor, EC50=10.0 nM, QED=0.397, Ro5=1) for Cystic Fibrosis — lacks ROCK2 IC50 & hERG counter-screen.