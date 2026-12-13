## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `UNESBULIN` (`CHEMBL4594353`, ChEMBL `CHEMBL4594353`, PubChem CID `74223469`, CAS `1610964-64-1`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.822 kcal/mol`, QED `0.4679`, GPU MD `MARGINAL_BINDER` (`3x100 ps`, `mean RMSD = 3.372 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Leiomyosarcoma', 'Diffuse Intrinsic Pontine Glioma', 'Neoplasms']`, `mechs=[]`, `hERG=[]`, `acts=[]`, `ROCK2_lit_hits=1`
- **Evidence**: ChEMBL/USAN (`CHEMBL4594353`, `CAS 1610964-64-1`, `CID 74223469`) classifies **Unesbulin** (`PTC596`) as an `antineoplastic (mitotic inhibitor; tubulin binder)` indicated for `Leiomyosarcoma`, `Diffuse Intrinsic Pontine Glioma`, and `Neoplasms` (`QED 0.4679`), coupled with `MARGINAL_BINDER` MD drift (`3.372 A`). Systemic antimitotic cytotoxicity is disqualifying.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Cytotoxic mitotic tubulin binder (Unesbulin / PTC596, CAS 1610964-64-1) for leiomyosarcoma/DIPG + MARGINAL_BINDER MD drift (3.372 A).