## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `ECIRUCICLIB` (`CHEMBL5095060`, ChEMBL `CHEMBL5095060`, PubChem CID `118687700`, CAS `1868086-40-1`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.105 kcal/mol`, QED `0.4085`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 2.076 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Neoplasms']`, `mechs=[]`, `hERG=[]`, `acts=[['Cyclin-dependent kinase 4/cyclin D1', 'IC50', '=', '0.84'], ['CDK6/cyclin D1', 'IC50', '=', '1.82'], ['Unchecked', 'IC50', '=', '7.6'], ['MCF7', 'IC50', '=', '210.0']]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL (`CHEMBL5095060`, `CAS 1868086-40-1`, `CID 118687700`) shows **Eciruciclib** potently inhibits `CDK4/cyclin D1` (`IC50 = 0.84 nM`) and `CDK6/cyclin D1` (`IC50 = 1.82 nM`; `MCF7 IC50 = 210 nM`) with `Neoplasms` indication (`QED 0.4085`, `ALogP 4.57`). Antineoplastic cell-cycle CDK4/6 inhibition causes dose-limiting neutropenia, leukopenia, and anemia.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Oncology CDK4/CDK6 inhibitor (Eciruciclib, CDK4/D1 IC50=0.84 nM, CDK6/D1 IC50=1.82 nM, Neoplasms) carrying neutropenia & myelosuppression risk.