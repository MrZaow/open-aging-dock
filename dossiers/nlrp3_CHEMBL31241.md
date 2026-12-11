### Identity & Structural Profile
- **Compound**: `CHEMBL31241` (`BDBM50219519`, PubChem `CID 44278929`, SMILES `O=C(c1ccc2[nH]ccc2c1)N1CCC(N2C(=O)OCc3ccccc32)CC1`).
- **Target & MD**: NLRP3 (`nlrp3`), consensus docking `-9.811 kcal/mol`, MD `STABLE_BINDER` near `ALA227_A, ALA228_A, ARG578_A, ILE411_A, LEU628_A, MET408_A, MET661_A, PHE410_A, PHE575_A, PRO352_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Drug-Likeness & GPCR Off-Target**: MW `375.43`, `ALogP = 3.93`, `0` Ro5, TPSA `65.64`, **QED `0.74`**, `PAINS = 0`, `0` hERG hits, `0/1` active PubChem assay, `0` PubMed NLRP3 links. ChEMBL (`CHEMBL1135944`) documents **Oxytocin receptor binding (`Ki = 199.53 nM`)** as its only known bioactivity. Requires recombinant NLRP3 NACHT / cellular IL-1beta `IC50` determination and GPCR/oxytocin selectivity counter-screen.

### Verdict: UNCERTAIN_NEEDS_DATA
PAINS-free `STABLE_BINDER` (`QED 0.74`, `0` Ro5) inside the NLRP3 pocket, pending experimental NLRP3 efficacy confirmation and `199.5 nM` oxytocin receptor selectivity.