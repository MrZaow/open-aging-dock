### Identity & Structural Profile
- **Compound**: `CHEMBL31691` (`BDBM50219527`, PubChem `CID 44279348`, SMILES `O=C(c1ccc2ccoc2c1)N1CCC(N2C(=O)OCc3ccccc32)CC1`).
- **Target & MD**: NLRP3 (`nlrp3`), consensus docking `-9.773 kcal/mol`, MD `STABLE_BINDER` near `ALA227_A, ALA228_A, ARG578_A, GLN624_A, GLU629_A, ILE411_A, LEU628_A, MET408_A, MET661_A, PHE410_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Series & GPCR Comparison**: Benzofuran analog of `nlrp3_CHEMBL31241` (`MW 376.41`, `ALogP = 4.19`, `0` Ro5, QED `0.67`, `PAINS = 0`, `0/1` active PubChem assay, `0` PubMed NLRP3 links). ChEMBL (`CHEMBL1135944`) records **Oxytocin receptor `Ki = 398.11 nM`** (~2-fold weaker off-target than `CHEMBL31241` at `199.5 nM`). Requires experimental NLRP3 ATPase/IL-1beta `IC50` validation and GPCR selectivity profiling.

### Verdict: UNCERTAIN_NEEDS_DATA
Clean `STABLE_BINDER` on NLRP3 with attenuated `398.1 nM` oxytocin off-target vs `CHEMBL31241`, awaiting direct NLRP3 functional confirmation.