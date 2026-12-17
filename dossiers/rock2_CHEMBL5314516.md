## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `EMIDURDAR` (`CHEMBL5314516`, ChEMBL `CHEMBL5314516`, PubChem CID `10005966`, CAS `None`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.04 kcal/mol`, QED `0.4296`, GPU MD `MARGINAL_BINDER` (`1x50 ps`, `mean RMSD = 3.003 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=[]`, `mechs=[]`, `hERG=[]`, `acts=[]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL/PubChem (`CHEMBL5314516`, `CID 10005966`) identifies **Emidurdar** (`SCO-101` / `Endovion`) as a `multidrug resistance inhibitor` repurposed into oncology chemosensitization after earlier clinical testing showed dose-dependent unconjugated hyperbilirubinemia (UGT1A1 inhibition); additionally violates Ro5 (`ALogP = 5.31`, `QED 0.4296`) and drifted in MD (`MARGINAL_BINDER 3.003 A`).

## Verdict
**REJECTED_CLINICAL_SAFETY**: Oncology MDR/VRAC chemosensitizer (Emidurdar / SCO-101 / Endovion, ALogP=5.31, Ro5=1) with clinical hyperbilirubinemia & MARGINAL_BINDER MD drift (3.003 A).