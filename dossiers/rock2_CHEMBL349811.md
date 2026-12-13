## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `TULOPAFANT` (`CHEMBL349811`, ChEMBL `CHEMBL349811`, PubChem CID `44370579`, CAS `117101-67-4`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.509 kcal/mol`, QED `0.4487`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 1.787 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=[]`, `mechs=[]`, `hERG=[]`, `acts=[['Platelet-activating factor receptor', 'IC50', '=', '11.0'], ['Oryctolagus cuniculus', 'IC50', '=', '36.0']]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL (`CHEMBL349811`, `CAS 117101-67-4`, `CID 44370579`, `bbw=0`, `wd=False`) shows **Tulopafant** (`RP 59227`) inhibits the `Platelet-activating factor receptor` (`IC50 = 11.0 nM`; rabbit `IC50 = 36.0 nM`). Holds `1.787 A` `3x100 ps` MD stability (`-10.509 kcal/mol`), but `ALogP = 5.16` (`num_ro5_violations = 1`, `QED 0.4487`), historical clinical discontinuation for narrow efficacy/window, and missing `ROCK2 IC50` and `hERG` data preclude promotion.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Discontinued Phase 2 PAF receptor antagonist (Tulopafant, IC50=11 nM, ALogP=5.16, Ro5=1, STABLE_BINDER 1.787 A) lacking ROCK2 IC50 & hERG data.