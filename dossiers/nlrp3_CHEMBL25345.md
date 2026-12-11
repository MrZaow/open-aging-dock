### Identity & Structural Profile
- **Compound**: `CHEMBL25345` (PubChem `CID 10173681`, SMILES `COc1ccc(Cc2cc(C3CCN(C(=O)c4ccc5c(c4)OCO5)CC3)nc(N)n2)cc1`).
- **Target & MD**: NLRP3 (`nlrp3`), consensus docking `-9.327 kcal/mol`, MD `STABLE_BINDER` near `ALA227_A, ALA228_A, ARG578_A, GLN624_A, GLU629_A, ILE411_A, LEU628_A, MET661_A, PHE410_A, PHE575_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Immunomodulatory vs Cytotoxic Ambiguity**: `MW 446.51`, `ALogP = 3.41`, `0` Ro5, TPSA `99.80`, QED `0.64`, `PAINS = 0`, `0/9` active PubChem assays, `0` PubMed NLRP3 links. ChEMBL (`CHEMBL1133194`, `CHEMBL1142540`) reports **`Peritoneal macrophage IC50 = 600.0 nM`**, **`Mus musculus IC50 = 600.0 nM`**, and **`PBMC IC50 = 1,900.0 nM`**. While macrophage immunomodulation at `600 nM` could reflect inflammasome suppression, primary PBMC viability (`1.9 uM`) must be separated from overt immunotoxicity via ATP/LDH cytotoxicity controls plus direct NLRP3 ATPase/IL-1beta `IC50`.

### Verdict: UNCERTAIN_NEEDS_DATA
Potent `600 nM` macrophage and `1.9 uM` PBMC pharmacology (`CHEMBL1142540`) warrants direct NLRP3 efficacy vs primary leukocyte viability deconvolution.