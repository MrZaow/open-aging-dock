## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `ETRUMADENANT` (`CHEMBL4740383`, ChEMBL `CHEMBL4740383`, PubChem CID `135242184`, CAS `2239273-34-6`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.349 kcal/mol`, QED `0.4964`, GPU MD `MARGINAL_BINDER` (`1x50 ps`, `mean RMSD = 3.204 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Prostatic Neoplasms', 'Carcinoma, Non-Small-Cell Lung', 'Rectal Neoplasms', 'Prostatic Neoplasms, Castration-Resistant', 'Neoplasms', 'Carcinoma, Pancreatic Ductal']`, `mechs=[['Adenosine A2a receptor antagonist', 'CHEMBL251'], ['Adenosine A2b receptor antagonist', 'CHEMBL255']]`, `hERG=[]`, `acts=[['Adenosine receptor A2a', 'Kb', '=', '1.5'], ['Adenosine receptor A2b', 'Kb', '=', '2.0'], ['ADMET', 'Cmax', '=', '2748.08'], ['Adenosine receptor A2a', 'Ki', '=', '1.5']]`, `ROCK2_lit_hits=2`
- **Evidence**: ChEMBL (`CHEMBL4740383`, `CAS 2239273-34-6`, `CID 135242184`) annotates **Etrumadenant** (`AB928`) as an `Adenosine A2a/A2b receptor antagonist` (`Kb = 1.5 / 2.0 nM`) developed in `Prostatic`, `Non-Small-Cell Lung`, and `Rectal Neoplasms` (deprioritized in mCRPC) with high `PSA 139.42 A^2`, `QED 0.4964`, and `MARGINAL_BINDER` MD drift (`3.204 A`).

## Verdict
**REJECTED_CLINICAL_SAFETY**: Oncology immuno-oncology A2a/A2b antagonist (Etrumadenant / AB928, Kb=1.5/2.0 nM, PSA 139.42 A^2) for prostate/NSCLC/CRC + MARGINAL_BINDER MD drift (3.204 A).