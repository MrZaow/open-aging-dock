## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `CLOPIMOZIDE` (`CHEMBL2104161`, ChEMBL `CHEMBL2104161`, PubChem CID `65449`, CAS `53179-12-7`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.535 kcal/mol`, QED `0.3173`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 2.599 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=[]`, `mechs=[]`, `hERG=[]`, `acts=[['Toxoplasma gondii', 'IC50', '=', '1800.0'], ['SARS-CoV-2', 'IC50', '>', '20000.0'], ['SARS-CoV-2', 'IC50', '>', '19952.62']]`, `ROCK2_lit_hits=0`
- **Evidence**: PubChem/ChEMBL (`CHEMBL2104161`, `CAS 53179-12-7`, `CID 65449`, `QED 0.3173`, `ALogP = 6.51`, `Ro5=1`, `PSA 41.03 A^2`) identifies **Clopimozide** (`R 29764`) as an ultra-long-acting diphenylbutylpiperidine antipsychotic (pimozide analog). Carries severe D2 extrapyramidal/tardive dyskinesia risk, pimozide-class hERG/QT prolongation, and excessive lipophilicity.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Long-acting diphenylbutylpiperidine typical antipsychotic (Clopimozide / R-29764, ALogP=6.51, Ro5=1, QED 0.3173) — pimozide-class D2 EPS & QT/hERG risk.