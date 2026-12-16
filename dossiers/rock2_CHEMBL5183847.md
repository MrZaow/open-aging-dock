## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `ENSITRELVIR` (`CHEMBL5183847`, ChEMBL `CHEMBL5183847`, PubChem CID `None`, CAS `None`)
- **Atlas Metrics**: Phase `Phase 3`, Consensus Docking `-10.205 kcal/mol`, QED `0.3464`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 1.53 A`, `100.0%` persistence).

## Verified ChEMBL Pharmacology & Safety
- **Indications / Mechanisms**: `inds=['Liver Diseases', 'Kidney Diseases', 'COVID-19', 'Severe Acute Respiratory Syndrome']`, `mechs=[]`, `hERG=[]`, `acts=[['Replicase polyprotein 1ab', 'IC50', '=', '0.013'], ['SARS-CoV-2', 'IC50', '=', '370.0'], ['Vero C1008', 'CC50', '>', '100000.0']]`
- **Evidence**: SARS-CoV-2 3CLpro inhibitor (IC50=13 nM, Vero CC50>100,000 nM) holding 1.530 A MD stability; requires ROCK2 IC50, QED 0.3464 / PSA 120.68 A^2 exposure check, and CYP3A4 DDI management.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Approved/Phase 3 oral 3CLpro antiviral (Ensitrelvir, IC50=13 nM, Vero CC50>100 uM, STABLE_BINDER 1.530 A) needing ROCK2 IC50, hERG & CYP3A DDI check.