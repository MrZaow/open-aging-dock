## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `GIMATECAN` (`CHEMBL113051`, ChEMBL `CHEMBL113051`, PubChem CID `9577124`, CAS `None`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.027 kcal/mol`, QED `0.2939`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 2.235 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Neoplasms', 'Myelodysplastic Syndromes', 'Central Nervous System Neoplasms', 'Small Cell Lung Carcinoma', 'Pancreatic Neoplasms']`, `mechs=[['DNA topoisomerase I inhibitor', 'CHEMBL1781']]`, `hERG=[]`, `acts=[['NON-PROTEIN TARGET', 'IC50', '=', '15.0'], ['NCI-H460', 'IC50', '=', '20.0'], ['HT-29', 'IC50', '=', '56.0'], ['HT-29', 'IC50', '=', '70.0']]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL/USAN (`CHEMBL113051`, `CID 9577124`) annotates **Gimatecan** as an `antineoplastic (camptothecin derivative)` `DNA topoisomerase I inhibitor` (`QED 0.2939`, `PSA 103.01 A^2`) indicated for `Neoplasms`, `Myelodysplastic Syndromes`, `Small Cell Lung Carcinoma`, and `Pancreatic Neoplasms`. Causes dose-limiting neutropenia, thrombocytopenia, diarrhea, and genotoxic DNA strand breaks.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Cytotoxic camptothecin DNA topoisomerase I inhibitor (Gimatecan, QED 0.2939) for MDS/SCLC/pancreatic cancer — severe myelosuppression & DNA damage.