### Identity & Structural Profile
- **Compound**: `CHEMBL12380` (`BDBM50474008`, PubChem `CID 10873732`, SMILES `CC1(C)C=C(n2ccccc2=O)c2cc(S(=O)(=O)Nc3ccc(C#N)cc3)ccc2O1`).
- **Target & MD**: NLRP3 (`nlrp3`), consensus docking `-9.782 kcal/mol`, MD `STABLE_BINDER` near `ALA227_A, ALA228_A, ARG351_A, ARG578_A, GLU629_A, ILE411_A, ILE574_A, LEU628_A, MET661_A, PHE410_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Drug-Likeness & Hemodynamic Off-Target**: MW `433.49`, `ALogP = 3.58`, `0` Ro5, TPSA `101.19`, QED `0.68`, `PAINS = 0`, `0/7` active PubChem assays, `0` PubMed NLRP3 links. ChEMBL (`CHEMBL1135733`) reports **`Rattus norvegicus EC50 = 263.03 nM`**, characteristic of `2,2-dimethyl-2H-chromene` potassium-channel opener vasorelaxants. Because systemic `263 nM` K_ATP activation causes dose-limiting hypotension and reflex tachycardia, direct NLRP3 inhibition `IC50` and vascular channel counter-screening are required.

### Verdict: UNCERTAIN_NEEDS_DATA
Clean `STABLE_BINDER` inside NLRP3 (`QED 0.68`), contingent on direct NLRP3 inflammasome validation and elimination of `263 nM` vascular K-channel activity.