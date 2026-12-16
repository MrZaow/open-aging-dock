## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `CP-195543` (`CHEMBL301829`, ChEMBL `CHEMBL301829`, PubChem CID `9823886`, CAS `204981-48-6`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.143 kcal/mol`, QED `0.5876`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 1.893 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Arthritis, Rheumatoid']`, `mechs=[['Leukotriene B4 receptor antagonist', 'CHEMBL2095160']]`, `hERG=[]`, `acts=[['Leukotriene B4 receptor', 'IC50', '=', '56.0'], ['Leukotriene B4 receptor', 'IC50', '=', '2.0'], ['Leukotriene B4 receptor', 'IC50', '=', '6.8'], ['Leukotriene B4 receptor', 'IC50', '=', '2.4']]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL/EuropePMC (`CHEMBL301829`, `CAS 204981-48-6`, `CID 9823886`, `bbw=0`, `wd=False`, `PMID 9618393`) shows **CP-195543** is a selective `Leukotriene B4 receptor antagonist` (`IC50 = 2.0-56.0 nM`, human neutrophil `Ki = 4.9 nM`) evaluated to Phase 2 for `Arthritis, Rheumatoid` (discontinued). Holds `1.893 A` MD stability, but violates Ro5 lipophilicity (`ALogP = 5.36`, `Ro5=1`) and lacks `ROCK2 IC50` and `hERG` data.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Phase 2 oral LTB4 receptor antagonist (CP-195543, IC50=2.0-56 nM, ALogP=5.36, Ro5=1, STABLE_BINDER 1.893 A) lacking ROCK2 IC50 & hERG data.