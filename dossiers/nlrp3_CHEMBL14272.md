### Identity & Structural Profile
- **Compound**: `CHEMBL14272` (PubChem `CID 44269419`, SMILES `CC1CCC(=NNc2ccc3ccccc3c2)c2ncc(C(=O)O)c(=O)n21`).
- **Target & MD**: NLRP3 (`nlrp3`), consensus docking `-9.416 kcal/mol`, MD `STABLE_BINDER` near `ALA227_A, ALA228_A, ARG578_A, GLN624_A, GLU629_A, ILE411_A, LEU628_A, MET661_A, PHE410_A, PHE575_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Hydrazone Genotoxicity & Potent In Vivo Bioactivity**: `MW 362.39`, `ALogP = 3.27`, QED `0.70`, PAINS `0`, triggering **`Dundee:imine`**, **`Dundee:Michael acceptor`**, and **`Dundee:Oxygen-nitrogen single bond`** on the 2-naphthylhydrazone motif (`0/2` active PubChem assays, `0` PubMed NLRP3 links). ChEMBL (`CHEMBL1122265`) records potent in vivo rat systemic activity (`ID50 = 0.77 umol/kg`). Hydrolytic cleavage of arylhydrazones liberates mutagenic/hepatotoxic 2-naphthylhydrazine alongside electrophilic reactivity.

### Verdict: REJECTED_CLINICAL_SAFETY
Hydrolytically labile 2-naphthylhydrazone (`Dundee:imine`/`Michael acceptor`) with mutagenic hydrazine release hazard and potent `0.77 umol/kg` systemic bioactivity.