## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `ELOPIPRAZOLE` (`CHEMBL292187`, ChEMBL `CHEMBL292187`, PubChem CID `208917`, CAS `115464-77-2`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.273 kcal/mol`, QED `0.5516`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 0.87 A`, `100.0%` persistence).

## Verified ChEMBL Pharmacology & Safety
- **Indications / Mechanisms**: `inds=[]`, `mechs=[]`, `hERG=[]`, `acts=[['D(2) dopamine receptor', 'Ki', '=', '0.45'], ['Adrenergic receptor alpha-1', 'Ki', '=', '220.0'], ['Serotonin 2 (5-HT2) receptor', 'Ki', '=', '120.0']]`
- **Evidence**: Extreme CNS D2 receptor blockade (`Ki=0.45 nM`) alongside 5-HT2 and Alpha-1 antagonism; severe EPS/orthostatic/endocrine risks.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Subnanomolar Dopamine D2 receptor antipsychotic (Elopiprazole, D2 Ki=0.45 nM, 5-HT2 Ki=120 nM, Alpha-1 Ki=220 nM).