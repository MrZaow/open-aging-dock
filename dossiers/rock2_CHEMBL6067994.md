## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `VORBIPIPRANT` (`CHEMBL6067994`, ChEMBL `CHEMBL6067994`, PubChem CID `71186236`, CAS `1417742-86-9`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-9.871 kcal/mol`, QED `0.6241`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 1.766 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Arthritis, Rheumatoid', 'Neoplasms', 'Autoimmune Diseases']`, `mechs=[['Prostanoid EP4 receptor antagonist', 'CHEMBL1836']]`, `hERG=[]`, `acts=[]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL (`CHEMBL6067994`, `CAS 1417742-86-9`, `CID 71186236`, `bbw=0`, `wd=False`, `QED 0.6241`, `Ro5=0`, `ALogP=4.95`, `PSA 69.64 A^2`) annotates **Vorbipiprant** (`CR6086`) as a selective `Prostanoid EP4 receptor antagonist` (`CHEMBL1836`) evaluated in Phase 2 `Rheumatoid Arthritis` and Phase 1b/2a MSS colorectal cancer (no DLTs up to 180 mg BID), with **updated GPU MD confirming `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 1.766 A`, `100.0%` persistence)**. Lacks direct `ROCK2 IC50`, `EP4` potency values in ChEMBL, and `hERG` data.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Oral Phase 2 EP4 antagonist (Vorbipiprant / CR6086, QED 0.6241, newly confirmed STABLE_BINDER 1.766 A, bbw=0) lacking ROCK2 IC50 & hERG data.