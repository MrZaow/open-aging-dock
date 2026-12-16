## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `PX-102` (`CHEMBL3822773`, ChEMBL `CHEMBL3822773`, PubChem CID `118374999`, CAS `1268244-88-7`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.238 kcal/mol`, QED `0.2357`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 1.22 A`, `100.0%` persistence).

## Verified ChEMBL Pharmacology & Safety
- **Indications / Mechanisms**: `inds=['Non-alcoholic Fatty Liver Disease']`, `mechs=[['Bile acid receptor FXR agonist', 'CHEMBL2047']]`, `hERG=[]`, `acts=[['Bile acid receptor', 'EC50', '=', '1094.0'], ['Bile acid receptor', 'EC50', '=', '186.0'], ['Bile acid receptor', 'EC50', '=', '209.0']]`
- **Evidence**: Inhibits/activates FXR (`EC50=186-209 nM`) in NAFLD with poor drug-likeness (`QED 0.2357`).

## Verdict
**REJECTED_CLINICAL_SAFETY**: Farnesoid X receptor agonist (PX-102, FXR EC50=186-209 nM, QED 0.2357) with severe FXR pruritus, LDL elevation, and very low QED.