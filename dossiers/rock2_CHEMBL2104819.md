## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `LETRAZURIL` (`CHEMBL2104819`, ChEMBL `CHEMBL2104819`, PubChem CID `59745`, CAS `103337-74-2`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.003 kcal/mol`, QED `0.7432`, GPU MD `MARGINAL_BINDER` (`1x50 ps`, `mean RMSD = 4.256 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=[]`, `mechs=[]`, `hERG=[]`, `acts=[['SARS-CoV-2', 'IC50', '>', '20000.0'], ['SARS-CoV-2', 'IC50', '>', '19952.62']]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL/PubChem (`CHEMBL2104819`, `CAS 103337-74-2`, `CID 59745`, `bbw=0`, `wd=False`, `QED 0.7432`, `Ro5=0`, `PSA 91.54 A^2`) shows **Letrazuril** is an inactive/dormant oral antiprotozoal (historically studied in AIDS cryptosporidiosis) with zero ChEMBL mechanism/indication/`hERG` records, zero `ROCK2 IC50`, and pronounced `MARGINAL_BINDER` MD drift (`4.256 A`).

## Verdict
**UNCERTAIN_NEEDS_DATA**: Dormant oral antiprotozoal (Letrazuril, QED 0.7432, bbw=0) with MARGINAL_BINDER MD drift (4.256 A) and zero ChEMBL target, hERG & ROCK2 data.