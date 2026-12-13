## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `LUT-014` (`CHEMBL5095249`, ChEMBL `CHEMBL5095249`, PubChem CID `None`, CAS `None`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.582 kcal/mol`, QED `0.22`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 1.419 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Evidence**: ChEMBL (`CHEMBL5095249`, `ALogP = 6.66`, `Ro5 = 2`, `PSA = 113.53 A^2`, `oral=False`) and EuropePMC (`PMID:38405632`, `PMID:33910927`) identify **LUT-014** as a **topical BRAF inhibitor** developed for `Radiodermatitis` and EGFR-inhibitor skin toxicities in cancer patients. Systemic BRAF inhibition drives paradoxical MAPK pathway activation and cutaneous/secondary neoplasia risks, alongside prohibitive lipophilicity (`ALogP = 6.66`) and non-oral formulation.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Topical-only oncology BRAF kinase inhibitor (LUT-014, ALogP=6.66, Ro5=2, QED=0.22) for radiodermatitis — paradoxical MAPK activation & non-oral PK.