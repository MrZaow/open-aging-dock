## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `SITAGLIPTIN FENILALANIL` (`CHEMBL5314442`, ChEMBL `CHEMBL5314442`, PubChem CID `164886617`, CAS `1339955-03-1`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.424 kcal/mol`, QED `0.3293`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 2.749 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=[]`, `mechs=[]`, `hERG=[]`, `acts=[]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL (`CHEMBL5314442`, `CAS 1339955-03-1`, `CID 164886617`, `bbw=0`, `wd=False`, `MW 554.50`, `Ro5=1`, `QED 0.3293`, `PSA 106.14 A^2`) is a dipeptidyl phenylalanyl prodrug of sitagliptin (`dipeptidyl aminopeptidase-IV inhibitors`) holding `2.749 A` MD stability. Requires `ROCK2 IC50` for both intact prodrug and cleaved sitagliptin, `hERG` data, and plasma peptidase cleavage stability.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Phenylalanyl-sitagliptin DPP-4 prodrug (Sitagliptin fenilalanil, MW 554.50, Ro5=1, QED 0.3293, STABLE_BINDER 2.749 A, bbw=0) lacking ROCK2 IC50 & hERG data.