### Identity & Structural Profile
- **Compound**: `CHEMBL9220` (`BDBM50005471`, PubChem `CID 44265911`, SMILES `O=C(NC/C=C/c1ccccc1)c1cc2ccccc2[nH]1`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking `-10.41 kcal/mol`, MD **`STABLE_BINDER`**, directly engaging catalytic **`TYR151_A`** and cofactor **`NAD302_A`** plus `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, PHE185_A, SER138_A, THR246_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Drug-Likeness & Off-Target**: MW `276.34`, `ALogP = 3.61`, `0` Ro5 violations, TPSA `44.89`, **QED `0.75`**, `PAINS = 0`, `0/1` active PubChem assays, `0` PubMed 15-PGDH links. However, ChEMBL (`CHEMBL1125403`) reports potent **Cholecystokinin receptor type A (CCK-A) `Ki = 180.0 nM`**. Fragment-like indole-cinnamylamide also warrants metabolic/CYP check on the allylic cinnamyl chain and direct 15-PGDH `IC50` verification.

### Verdict: UNCERTAIN_NEEDS_DATA
Engages catalytic `TYR151_A` and `NAD302_A` with high QED (`0.75`), but `180 nM` CCK-A GPCR activity requires counter-screening and SAR selectivity separation.