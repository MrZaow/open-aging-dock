### Identity & Structural Profile
- **Compound**: `CHEMBL30827` (`CBDivE_006186`, PubChem `CID 5074425`, SMILES `CN1CCN(CC(=O)Nc2c3c(nc4ccccc24)N(Cc2ccccc2)CC3)CC1`).
- **Target & MD**: NLRP3 (`nlrp3`), consensus docking `-9.347 kcal/mol`, MD `STABLE_BINDER` near `ALA227_A, ARG351_A, ARG578_A, ASP662_A, GLN624_A, GLU629_A, ILE411_A, ILE574_A, LEU628_A, MET661_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Drug-Likeness & Data Gaps**: Tetrahydroacridine-piperazine acetamide (`MW 415.54`, `ALogP = 2.98`, `0` Ro5, TPSA `51.71`, QED `0.69`, `PAINS = 0`, `0/4` active PubChem assays, `0` PubMed NLRP3 links). ChEMBL `non_nm_activities` (`CHEMBL1149323`) shows **ABCB1 MDR ratio `7.5`** (`MRP1 1.1`) and mild `MCF7 Toxicity = 21.0%` without `nM` target validation. Requires recombinant NLRP3 ATPase / IL-1beta `IC50` (`nM`), hERG, and AChE counter-screens (given the tacrine-like tricyclic ring).

### Verdict: UNCERTAIN_NEEDS_DATA
Ro5-compliant `STABLE_BINDER` on NLRP3 (`ALogP 2.98`), awaiting NLRP3 potency validation and ABCB1/AChE/hERG counter-screening.