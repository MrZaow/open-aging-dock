## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `MIRICORILANT` (`CHEMBL4297602`, ChEMBL `CHEMBL4297602`, PubChem CID `66550324`, CAS `1400902-13-7`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.796 kcal/mol`, QED `0.6062`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 1.225 A`, `100.0%` persistence).

## Verified ChEMBL Pharmacology & Safety
- **Indications / Mechanisms**: `inds=['Non-alcoholic Fatty Liver Disease', 'Weight Gain', 'Alcoholism', 'Psychotic Disorders']`, `mechs=[]`, `hERG=[]`, `acts=[['SARS-CoV-2', 'IC50', '>', '20000.0'], ['SARS-CoV-2', 'IC50', '>', '19952.62']]`
- **Evidence**: Evaluated in Phase 2 NAFLD/weight-gain (`bbw=0`, `QED 0.6062`, `1.225 A` MD); requires ROCK2 IC50, hERG, and glucocorticoid/hepatic transaminase counter-screening.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Oral Phase 2 selective GR/MR modulator Miricorilant (QED 0.6062, STABLE_BINDER 1.225 A, bbw=0) needing ROCK2 IC50, DILI/transaminase & hERG check.