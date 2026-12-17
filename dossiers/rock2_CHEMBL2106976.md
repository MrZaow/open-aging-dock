## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `MILENPERONE` (`CHEMBL2106976`, ChEMBL `CHEMBL2106976`, PubChem CID `65489`, CAS `59831-64-0`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-9.95 kcal/mol`, QED `0.6163`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 1.827 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=[]`, `mechs=[]`, `hERG=[]`, `acts=[['SARS-CoV-2', 'IC50', '>', '100000.0'], ['SARS-CoV-2', 'IC50', '>', '100000.0'], ['SARS-CoV-2', 'IC50', '>', '100000.0'], ['SARS-CoV-2', 'IC50', '>', '100000.0']]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL/USAN (`CHEMBL2106976`, `CAS 59831-64-0`, `CID 65489`) classifies **Milenperone** (`R-34009`) under `antianxiety agents/neuroleptics (4'-fluoro-4-piperidinobutyrophenone derivatives)`. Evaluative dopamine `D2` receptor antagonist neuroleptic tested for psychogeriatric agitation/aggression; butyrophenone antipsychotics carry extrapyramidal symptoms, tardive dyskinesia, sedation, hypotension, and QT/hERG risk unsuitable for chronic aging therapy.

## Verdict
**REJECTED_CLINICAL_SAFETY**: 4'-Fluoro-4-piperidinobutyrophenone neuroleptic antipsychotic (Milenperone / R-34009, CAS 59831-64-0) carrying D2 EPS, sedation, and QT/hERG class liability.