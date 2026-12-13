## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `PEBEZERTINIB` (`CHEMBL6068412`, ChEMBL `CHEMBL6068412`, PubChem CID `163280903`, CAS `2769954-39-2`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.688 kcal/mol`, QED `0.2257`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 2.399 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Neoplasms']`, `mechs=[]`, `hERG=[]`, `acts=[]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL/USAN (`CHEMBL6068412`, `CAS 2769954-39-2`, `CID 163280903`) annotates **Pebezertinib** (`BLU-451`) as an `epidermal growth factor receptor (EGFR)` tyrosine kinase inhibitor indicated for `Neoplasms` (`QED 0.2257`, `ALogP 5.65`, `Ro5=1`, `PSA 96.76 A^2`). Antineoplastic EGFR inhibition causes severe acneiform rash, diarrhea, mucositis, hepatotoxicity, and interstitial lung disease.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Oncology EGFR tyrosine kinase inhibitor (Pebezertinib / BLU-451, Neoplasms, QED 0.2257, ALogP=5.65, Ro5=1) carrying rash, GI & ILD toxicity.