## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `SOFNOBRUTINIB` (`CHEMBL4209441`, ChEMBL `CHEMBL4209441`, PubChem CID `87056204`, CAS `1646608-10-7`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.334 kcal/mol`, QED `0.324`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 2.482 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Neoplasms']`, `mechs=[]`, `hERG=[['IC50', '=', '24000.0', 'nM']]`, `acts=[['Tyrosine-protein kinase BTK', 'IC50', '=', '4.2'], ['Tyrosine-protein kinase BTK', 'IC50', '=', '0.39'], ['Tyrosine-protein kinase BTK', 'IC50', '=', '19.0'], ['Tyrosine-protein kinase BTK', 'IC50', '=', '14.0']]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL (`CHEMBL4209441`, `CAS 1646608-10-7`, `CID 87056204`) shows **Sofnobrutinib** (`AS-0871`) is a `BTK` tyrosine kinase inhibitor (`IC50 = 0.39-19.0 nM`, `hERG IC50 = 24,000 nM`) annotated for `Neoplasms` (`QED 0.324`, `PSA 136.77 A^2`). Systemic BTK kinase inhibition carries chronic B-cell immunosuppression, serious infections, hemorrhage, and cytopenia risks.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Oncology-tagged BTK inhibitor (Sofnobrutinib / AS-0871, BTK IC50=0.39-19 nM, Neoplasms, QED 0.324, PSA 136.77 A^2) carrying BTK bleeding/cytopenia/infection risk.