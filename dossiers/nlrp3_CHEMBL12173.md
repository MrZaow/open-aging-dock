### Identity & Structural Profile
- **Compound**: `CHEMBL12173` (PubChem `CID 10717265`, SMILES `O=C1NC(=O)C(CC#Cc2ccc(F)c(F)c2)(S(=O)(=O)c2ccc(F)cc2)S1`).
- **Target & MD**: NLRP3 (`nlrp3`), consensus docking `-9.37 kcal/mol`, MD `STABLE_BINDER` near `ALA227_A, ALA228_A, ARG351_A, ARG578_A, GLN624_A, GLU629_A, ILE411_A, ILE574_A, LEU628_A, PHE575_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Structural & Bioactivity Gaps**: Fluorinated sibling of `CHEMBL11940` (`MW 425.41`, `ALogP = 3.00`, `0` Ro5, TPSA `80.31`, QED `0.60`, `PAINS = 0`, `0/1` active PubChem assay, `0` PubMed NLRP3 links). Beaker flags `Dundee:thioester` and `Dundee:triple bond`; ChEMBL (`CHEMBL1131377`) shows only `Mus musculus Decrease = 33.0%` (`0` nM enzyme potency). Needs direct NLRP3 `IC50`, hydrolytic TZD-ring stability, and PPARgamma counter-screening.

### Verdict: UNCERTAIN_NEEDS_DATA
Fluorinated sibling of `CHEMBL11940` lacking `nM` NLRP3 data and requiring ring-stability and PPARgamma selectivity verification.