## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `SEGANSERIN` (`CHEMBL1742436`, ChEMBL `CHEMBL1742436`, PubChem CID `71767`, CAS `87729-89-3`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.53 kcal/mol`, QED `0.3901`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 2.155 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=[]`, `mechs=[]`, `hERG=[]`, `acts=[['SARS-CoV-2', 'IC50', None, '7590.0'], ['SARS-CoV-2', 'IC50', None, '7585.78'], ['SARS-CoV-2', 'IC50', '>', '100000.0'], ['SARS-CoV-2', 'IC50', '>', '100000.0']]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL/USAN (`CHEMBL1742436`, `CAS 87729-89-3`, `CID 71767`, `bbw=0`, `wd=False`) classifies **Seganserin** (`R-56413`) as a `serotonin 5-HT2 receptor antagonist` (`5-HT2A/2C`, `t1/2 ~26 h`) discontinued after Phase 2 insomnia/anxiety studies. Holds `2.155 A` MD stability, but shows `ALogP = 5.42` (`Ro5=1`), low `QED 0.3901`, `PSA 37.61 A^2`, and lacks `ROCK2 IC50`, `hERG`, and `5-HT2B` valvulopathy profiling.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Discontinued Phase 2 5-HT2A/2C antagonist (Seganserin / R-56413, QED 0.3901, ALogP=5.42, Ro5=1, STABLE_BINDER 2.155 A) lacking ROCK2 IC50, hERG & 5-HT2B check.