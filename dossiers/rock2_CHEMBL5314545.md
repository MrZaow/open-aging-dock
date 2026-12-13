## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `TIBREMCICLIB` (`CHEMBL5314545`, ChEMBL `CHEMBL5314545`, PubChem CID `146277756`, CAS `2397678-18-9`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-11.282 kcal/mol`, QED `0.3874`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 2.803 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Neoplasms']`, `mechs=[]`, `hERG=[]`, `acts=[]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL/USAN (`CHEMBL5314545`, `CAS 2397678-18-9`, `CID 146277756`) annotates **Tibremciclib** as an antineoplastic `cyclin dependent kinase inhibitor` indicated for `Neoplasms` (`QED 0.3874`, `MW 518.62`, `ALogP 4.94`, `Ro5=1`). Chronic CDK4/6 inhibition causes dose-limiting neutropenia, leukopenia, and thrombocytopenia.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Oncology CDK4/CDK6 inhibitor (Tibremciclib, CAS 2397678-18-9, Neoplasms, MW 518.62, Ro5=1, QED 0.3874) carrying myelosuppression & neutropenia risk.