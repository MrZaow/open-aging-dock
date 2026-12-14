## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `MAPRACORAT` (`CHEMBL2103876`, ChEMBL `CHEMBL2103876`, PubChem CID `24795088`, CAS `887375-26-0`)
- **Atlas Metrics**: Phase `Phase 3`, Consensus Docking `-10.389 kcal/mol`, QED `0.4623`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 0.963 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Evidence**: ChEMBL (`CHEMBL2103876`, `CAS 887375-26-0`, `CID 24795088`) annotates **Mapracorat** (`BOL-303242-X`) as a **`Glucocorticoid receptor agonist` (`CHEMBL2034`)** developed purely topically for atopic dermatitis, psoriasis, and dry eye (`ALogP = 5.69`, `num_ro5_violations = 1`, `oral=False`). Systemic glucocorticoid agonism causes immunosuppression, hyperglycemia, osteopenia, and HPA suppression.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Topical/ophthalmic-only glucocorticoid receptor agonist (Mapracorat / BOL-303242-X, ALogP=5.69, Ro5=1) for dermatitis/dry eye — steroid class & non-oral PK.