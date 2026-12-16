## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `CIVOREBRUTINIB` (`CHEMBL5314512`, ChEMBL `CHEMBL5314512`, PubChem CID `132162130`, CAS `2155853-43-1`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.26 kcal/mol`, QED `0.5498`, GPU MD `MARGINAL_BINDER` (`1x50 ps`, `mean RMSD = 4.144 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Neoplasms']`, `mechs=[]`, `hERG=[]`, `acts=[]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL (`CHEMBL5314512`, `CAS 2155853-43-1`, `CID 132162130`) annotates **Civorebrutinib** (`EVER001`) as a `BTK inhibitor` with `Neoplasms` indication in ChEMBL (also trialed in immune membranous nephropathy; `PSA 136.08 A^2`), alongside severe `MARGINAL_BINDER` MD drift (`4.144 A`). BTK-class infection/cytopenia/bleeding liability and poor binding stability.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Reversible-covalent BTK inhibitor (Civorebrutinib / EVER001, Neoplasms, PSA 136.08 A^2) carrying BTK immunosuppression/bleeding risk + MARGINAL_BINDER (4.144 A).