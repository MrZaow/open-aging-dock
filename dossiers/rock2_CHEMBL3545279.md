## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `EFATUTAZONE` (`CHEMBL3545279`, ChEMBL `CHEMBL3545279`, PubChem CID `9832447`, CAS `223132-37-4`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.583 kcal/mol`, QED `0.341`, GPU MD `MARGINAL_BINDER` (`1x50 ps`, `mean RMSD = 3.846 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Liposarcoma', 'Neoplasms', 'Multiple Myeloma', 'Carcinoma, Non-Small-Cell Lung', 'Colorectal Neoplasms', 'Thyroid Neoplasms']`, `mechs=[['Peroxisome proliferator-activated receptor gamma agonist', 'CHEMBL235']]`, `hERG=[]`, `acts=[['Peroxisome proliferator-activated receptor gamma', 'EC50', '=', '0.038'], ['Peroxisome proliferator-activated receptor gamma', 'EC50', '=', '1.0']]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL (`CHEMBL3545279`, parent `CHEMBL3545280`, `CAS 223132-37-4`, `CID 9832447`) documents **Efatutazone** (`CS-7017`, in-house development suspended) as a `PPAR gamma agonist` (`EC50 = 0.038-1.0 nM`) for `Liposarcoma`/`NSCLC`/`Colorectal Neoplasms` (`MW 575.52`, `ALogP 5.04`, `Ro5=2`, `QED 0.341`) with severe `MARGINAL_BINDER` MD drift (`3.846 A`). Carries PPARgamma CHF/edema, bone-loss, and carcinogenicity liabilities.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Suspended oncology picomolar PPARgamma agonist (Efatutazone HCl / CS-7017, EC50=0.038 nM, Ro5=2, QED 0.341) + MARGINAL_BINDER MD drift (3.846 A).