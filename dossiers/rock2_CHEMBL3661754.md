## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `DENIFANSTAT` (`CHEMBL3661754`, ChEMBL `CHEMBL3661754`, PubChem CID `66548316`, CAS `1399177-37-7`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.102 kcal/mol`, QED `0.6017`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 0.991 A`, `100.0%` persistence).

## Verified ChEMBL Pharmacology & Safety
- **Indications / Mechanisms**: `inds=['Astrocytoma', 'Non-alcoholic Fatty Liver Disease', 'Colonic Neoplasms', 'Breast Neoplasms']`, `mechs=[]`, `hERG=[]`, `acts=[['Fatty acid synthase', 'IC50', '=', '52.0'], ['Fatty acid synthase', 'IC50', '=', '180.0'], ['Unchecked', 'IC50', '=', '40.0']]`
- **Evidence**: Blocks FASN (`IC50=52.0-180.0 nM`) across astrocytoma, colon cancer, and MASH; chronic systemic FASN blockade triggers alopecia, dry eye, and hand-foot skin reactions.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Fatty acid synthase inhibitor (Denifanstat, FASN IC50=40-52 nM) with oncology/steatosis indications and severe mucocutaneous/alopecia AE.