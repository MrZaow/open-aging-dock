## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `RX-518` (`CHEMBL4297486`, ChEMBL `CHEMBL4297486`, PubChem CID `117909640`, CAS `1660963-42-7`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.233 kcal/mol`, QED `0.2878`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 2.96 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=[]`, `mechs=[]`, `hERG=[]`, `acts=[['Epidermal growth factor receptor', 'IC50', '<', '100.0'], ['Epidermal growth factor receptor', 'IC50', '<', '100.0'], ['Tyrosine-protein kinase BTK', 'IC50', '<', '100.0'], ['Fibroblast growth factor receptor 1', 'IC50', '=', '300.0']]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL (`CHEMBL4297486`, `CAS 1660963-42-7`, `CID 117909640`) shows **RX-518** (`Olafertinib` / `CK-101`) inhibits `EGFR` (`IC50 < 100.0 nM`), `BTK` (`IC50 < 100.0 nM`), and `FGFR1` (`IC50 = 300.0 nM`) with poor drug-likeness (`QED 0.2878`, `MW 530.58`, `Ro5=1`). Multi-kinase EGFR/BTK blockade carries rash, diarrhea, pneumonitis, hemorrhage, and immunosuppression hazards.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Oncology multi-kinase EGFR/BTK/FGFR1 inhibitor (RX-518 / Olafertinib, EGFR & BTK IC50<100 nM, QED 0.2878) carrying skin, GI, bleeding & ILD toxicity.