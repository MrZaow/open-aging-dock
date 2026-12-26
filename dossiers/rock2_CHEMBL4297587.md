## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `VOROLANIB` (`CHEMBL4297587`, ChEMBL `CHEMBL4297587`, PubChem CID `None`, CAS `None`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-9.838 kcal/mol`, QED `0.6418`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 1.681 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Evidence**: ChEMBL (`CHEMBL4297587`, `ALogP = 2.75`, `Ro5 = 0`, `PSA = 97.54 A^2`) and EuropePMC (`PMID:42870606`, `PMID:42244875`) document **Vorolanib** as a multi-targeted anti-angiogenic **`VEGFR/PDGFR` tyrosine kinase inhibitor** (`HUVEC IC50 = 31.5 nM`, `HEK293 IC50 = 15.5-58.0 nM`) for `Small Cell Lung Carcinoma` and `Macular Degeneration`. Systemic VEGFR/PDGFR TKI inhibition carries hypertension, proteinuria, thrombosis, and hemorrhage class risks.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Oncology/anti-VEGF multi-targeted TKI (Vorolanib, HUVEC IC50=31.5 nM, QED=0.6418) for SCLC and wet AMD — VEGFR/PDGFR vascular & bleeding risk.