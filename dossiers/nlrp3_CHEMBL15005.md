### Identity & Structural Profile
- **Compound**: `CHEMBL15005` (`BDBM50125440`, PubChem `CID 10224456`, SMILES `O=c1c(-c2ccc(C(F)(F)F)cc2)cccn1C(CN1CCOCC1)c1ccccc1`).
- **Target & MD**: NLRP3 (`nlrp3`), consensus docking `-9.425 kcal/mol`, MD `STABLE_BINDER` near `ALA227_A, ALA228_A, ARG578_A, ASP662_A, GLN624_A, GLU629_A, ILE411_A, LEU628_A, PHE410_A, PRO352_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **CNS Opioid Off-Target**: `MW 428.45`, `ALogP = 4.46`, `0` Ro5, **`TPSA = 34.47 A^2`**, QED `0.60`, `PAINS = 0`, `0/3` active PubChem assays, `0` PubMed NLRP3 links. ChEMBL (`CHEMBL1136656`) identifies selective **Kappa-type opioid receptor activity (`IC50 = 700.0 nM`)** (`Delta/Mu > 10,000 nM`). Paired with low TPSA (`34.47 A^2`) favoring BBB penetration, `700 nM` kappa-opioid receptor engagement risks CNS dysphoria, sedation, and psychotomimetic side effects unless peripheralized and validated on NLRP3.

### Verdict: UNCERTAIN_NEEDS_DATA
Clean `STABLE_BINDER` in NLRP3, requiring experimental NLRP3 efficacy confirmation and elimination of CNS-penetrant `700 nM` kappa-opioid receptor activity.