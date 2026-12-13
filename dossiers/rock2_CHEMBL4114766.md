## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `ATUZABRUTINIB` (`CHEMBL4114766`, ChEMBL `CHEMBL4114766`, PubChem CID `73438222`, CAS `None`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.503 kcal/mol`, QED `0.2561`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 2.493 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Dermatitis, Atopic', 'Autoimmune Diseases']`, `mechs=[]`, `hERG=[['Inhibition', None, None, '%']]`, `acts=[['Tyrosine-protein kinase BTK', 'IC50', '=', '2.0'], ['ADMET', 'Cmax', '=', '604.13'], ['Tyrosine-protein kinase BTK', 'IC50', '=', '1.8'], ['Unchecked', 'IC50', '=', '216.0']]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL (`CHEMBL4114766`, `CID 73438222`) shows **Atuzabrutinib** (`PRN473`) is a discontinued topical `BTK` inhibitor (`IC50 = 1.8-2.0 nM`) for `Dermatitis, Atopic` / `Autoimmune Diseases` (`oral=False`, `QED 0.2561`, `MW 539.62`, `ALogP 5.67`, `Ro5=2`, `PSA 122.95 A^2`). Systemic BTK immunosuppression/bleeding risks plus failed Ro5/non-oral PK.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Discontinued topical BTK inhibitor (Atuzabrutinib / PRN473, BTK IC50=1.8-2.0 nM, QED 0.2561, MW 539.62, ALogP=5.67, Ro5=2) — systemic BTK & non-oral PK liability.