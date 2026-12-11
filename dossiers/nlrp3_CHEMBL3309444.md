### Identity & Structural Profile
- **Compound**: `CHEMBL3309444` (`BDBM50045714`, PubChem `CID 118705848`, SMILES `NS(=O)(=O)c1ccc(N2N=C(C(F)(F)F)CC2c2ccc3ccccc3c2)cc1`).
- **Target & MD**: NLRP3 (`nlrp3`), consensus docking `-9.814 kcal/mol`, MD `STABLE_BINDER` near `ALA227_A, ARG578_A, ASP662_A, GLN624_A, GLU629_A, ILE411_A, LEU628_A, MET408_A, MET661_A, PHE410_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Drug-Likeness & Bioactivity Gaps**: Dihydropyrazole benzenesulfonamide (`MW 419.43`, `ALogP = 4.36`, `0` Ro5, TPSA `75.76`, QED `0.69`, `PAINS = 0`, `0/6` active PubChem assays, `0` PubMed NLRP3 links). ChEMBL (`CHEMBL3352811`) reports **`NON-PROTEIN TARGET GI50 = 1,090.0 nM`** and **`Unchecked IC50 = 1,150.0 nM`** alongside weak `COX-2 (14,580 nM)`, `COX-1 (19,020 nM)`, and `HeLa GI50 (49,830 nM)`. Needs direct NLRP3 ATPase / IL-1beta `IC50` verification and counter-screening of the `1.09 uM` GI50 target.

### Verdict: UNCERTAIN_NEEDS_DATA
Clean `STABLE_BINDER` on NLRP3 (`QED 0.69`, `PAINS = 0`), requiring direct NLRP3 biochemical confirmation and deconvolution of its `1,090 nM` phenotypic GI50 activity.