## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `ORELABRUTINIB` (`CHEMBL4650321`, ChEMBL `CHEMBL4650321`, PubChem CID `91667513`, CAS `1655504-04-3`)
- **Atlas Metrics**: Phase `Phase 3`, Consensus Docking `-10.11 kcal/mol`, QED `0.5858`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 1.792 A`, `100.0%` persistence).

## Verified ChEMBL Pharmacology & Safety
- **Indications / Mechanisms**: `inds=['Multiple Sclerosis, Relapsing-Remitting', 'Leukemia, Lymphocytic, Chronic, B-Cell', 'Lymphoma, Follicular', 'Hodgkin Disease']`, `mechs=[['Tyrosine-protein kinase BTK inhibitor', 'CHEMBL5251']]`, `hERG=[]`, `acts=[['Tyrosine-protein kinase BTK', 'IC50', '=', '1.6'], ['Tyrosine-protein kinase BTK', 'IC50', '=', '20.0'], ['Epidermal growth factor receptor', 'IC50', '=', '5900.0']]`
- **Evidence**: Inhibits BTK (IC50=1.6-20.0 nM; EGFR 5900 nM) in CLL/MS; carries irreversible BTK bleeding and immunosuppressive risks.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Covalent irreversible BTK inhibitor (Orelabrutinib, BTK IC50=1.6 nM) causing hemorrhage, infections, and cytopenias.