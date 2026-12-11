### Identity & Structural Profile
- **Compound**: `CHEMBL37093` (`BDBM50452935`, PubChem `CID 14810882`, SMILES `c1ccc2cc(-c3noc(C4CN5CCC4CC5)n3)ccc2c1`).
- **Target & Docking**: CD38 (`cd38`), consensus docking `-10.486 kcal/mol` near `GLU146_A, NA7402_A, SER186_A, THR221_A, TRP125_A, TRP189_A, VAL185_A` (MD not run).

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Pharmacology & Gaps**: `MW 305.38`, `ALogP = 3.70`, `0` Ro5, `HBD = 0`, TPSA `42.16`, QED `0.72`, `PAINS = 0`, `0/2` active PubChem assays, `0` PubMed CD38 links. ChEMBL (`CHEMBL1125715`) records moderate **Serotonin 3 (`5-HT3`) receptor `IC50 = 1,479.11 nM`**. Quinuclidine basic amines require hERG and alpha7-nAChR counter-screening alongside OpenMM MD and recombinant CD38 NADase `IC50`.

### Verdict: UNCERTAIN_NEEDS_DATA
PAINS-free quinuclidinyl-oxadiazole (`QED 0.72`) in CD38 active site, requiring MD verification, CD38 `IC50`, and `1.48 uM` 5-HT3 / alpha7-nAChR / hERG profiling.