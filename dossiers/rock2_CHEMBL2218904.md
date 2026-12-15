## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `LORPIPRAZOLE` (`CHEMBL2218904`, ChEMBL `CHEMBL2218904`, PubChem CID `13748845`, CAS `None`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.325 kcal/mol`, QED `0.7797`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 1.871 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=[]`, `mechs=[]`, `hERG=[]`, `acts=[]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL/PubChem (`CHEMBL2218904`, `CID 13748845`, `bbw=0`, `wd=False`, `QED 0.7797`, `Ro5=0`, `PSA 37.19 A^2`) identifies **Lorpiprazole** as a phenylpiperazine SARI psychotropic (`5-HT2A/2C`, `alpha-1/2`, `H1`, `SERT` pharmacology; ChEMBL USAN stem tag lists `antiulcer agents` anomalously). Achieves `1.871 A` MD stability, but ChEMBL has zero target bioactivity, zero `hERG`, and zero `ROCK2 IC50` data; requires direct `ROCK2 IC50`, `hERG`, and trazodone/nefazodone-class orthostasis/hepatotoxicity profiling.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Phenylpiperazine SARI anxiolytic/psychotropic (Lorpiprazole, QED 0.7797, STABLE_BINDER 1.871 A, bbw=0) lacking ROCK2 IC50, hERG & monoamine safety panel.