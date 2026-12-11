### Identity & Structural Profile
- **Compound**: `CHEMBL60323` (`BDBM50045141`, PubChem `CID 14969535`, SMILES `COc1ccc(C(=O)N2CCC(N3C(=O)CCc4ccccc43)CC2)cc1`).
- **Target & Docking**: CD38 (`cd38`), consensus docking `-10.559 kcal/mol` spanning `ASP155_A, ASP156_A, GLU146_A, LYS129_A, NA7402_A, THR221_A, TRP125_A, TRP189_A, VAL185_A` (MD not yet run).

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Matched-Pair Series Comparison**: Replacing the `4-carbamoyl` group of `PROMISING_NOVEL` `cd38_CHEMBL59397` (`STABLE_BINDER`, `V1a IC50 = 11,000 nM`, `QED 0.89`) with `4-methoxy` maintains `MW 364.44`, `ALogP = 3.28`, `0` Ro5, **QED `0.84`**, `PAINS = 0` (`0/2` active PubChem assays, `0` PubMed CD38 links), but increases off-target **Vasopressin V1a receptor potency ~18-fold to `IC50 = 620.0 nM`** (`V2 > 100,000 nM` in `CHEMBL1126733`). Needs OpenMM MD, CD38 NADase `IC50`, and V1a vasoconstriction counter-screening.

### Verdict: UNCERTAIN_NEEDS_DATA
High-QED (`0.84`) CD38 analog lacking MD and carrying `620 nM` Vasopressin V1a off-target activity compared with `CHEMBL59397`.