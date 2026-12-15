## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `SENAPARIB` (`CHEMBL4802152`, ChEMBL `CHEMBL4802152`, PubChem CID `68389008`, CAS `1401682-78-7`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.364 kcal/mol`, QED `0.4796`, GPU MD `MARGINAL_BINDER` (`1x50 ps`, `mean RMSD = 3.436 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Neoplasms', 'Breast Neoplasms', 'Ovarian Neoplasms', 'Prostatic Neoplasms, Castration-Resistant']`, `mechs=[['Poly [ADP-ribose] polymerase-1 inhibitor', 'CHEMBL3105'], ['Poly [ADP-ribose] polymerase 2 inhibitor', 'CHEMBL5366']]`, `hERG=[]`, `acts=[]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL (`CHEMBL4802152`, `CAS 1401682-78-7`, `CID 68389008`) annotates **Senaparib** (`IMP4297`) as a `PARP-1/PARP-2 inhibitor` indicated for `Breast`, `Ovarian`, and `Castration-Resistant Prostatic Neoplasms`, plus `MARGINAL_BINDER` MD drift (`3.436 A`). Chronic PARP DNA-repair inhibition causes myelosuppression and MDS/AML risks.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Oncology PARP1/PARP2 DNA-repair inhibitor (Senaparib / IMP4297, CAS 1401682-78-7) for breast/ovarian/CRPC + MARGINAL_BINDER MD drift (3.436 A).