## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `VAMOTINIB` (`CHEMBL4297478`, ChEMBL `CHEMBL4297478`, PubChem CID `71475839`, CAS `1416241-23-0`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.562 kcal/mol`, QED `0.3936`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 1.836 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Leukemia, Myelogenous, Chronic, BCR-ABL Positive', 'Neoplasms']`, `mechs=[]`, `hERG=[]`, `acts=[['K562', 'IC50', '=', '1.0'], ['Tyrosine-protein kinase ABL1', 'IC50', '<', '20.0'], ['Tyrosine-protein kinase ABL1', 'IC50', '<', '20.0']]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL (`CHEMBL4297478`, `CAS 1416241-23-0`, `CID 71475839`) annotates **Vamotinib** (`PF-114`) as an antineoplastic `tyrosine kinase inhibitor` (`Tyrosine-protein kinase ABL1 IC50 < 20.0 nM`, `K562 IC50 = 1.0 nM`) indicated for `Leukemia, Myelogenous, Chronic, BCR-ABL Positive` and `Neoplasms` (`QED 0.3936`, `ALogP 4.46`, `MW 532.57`, `Ro5=1`). Cytostatic BCR-ABL TKI class carries cytopenias, dermatologic, and vascular adverse event liabilities.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Oncology BCR-ABL1 tyrosine kinase inhibitor (Vamotinib / PF-114, ABL1 IC50<20 nM, K562 IC50=1.0 nM) for CML carrying myelosuppression & vascular toxicity.