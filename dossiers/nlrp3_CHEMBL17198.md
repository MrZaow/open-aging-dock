### Identity & Structural Profile
- **Compound**: `CHEMBL17198` (PubChem `CID 10501649`, SMILES `Oc1ccc2c(c1)OC[C@@H](N1CCC(O)(c3ccc(C(F)(F)F)cc3)CC1)[C@H]2O`).
- **Target & MD**: NLRP3 (`nlrp3`), consensus docking `-9.258 kcal/mol`, MD `STABLE_BINDER` near `ALA227_A, ALA228_A, ARG578_A, ASP662_A, GLN624_A, GLU629_A, ILE411_A, LEU628_A, MET661_A, PHE410_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Unresolved 20 nM Hit & Ion-Channel Watch**: Structurally clean chroman-3,7-diol (`MW 409.40`, `ALogP = 3.19`, `0` Ro5, QED `0.71`, `PAINS = 0`, `alerts = []`, `0/2` active PubChem assays, `0` PubMed NLRP3 links). However, ChEMBL (`CHEMBL1131319`) logs **`Unchecked IC50 = 20.0 nM`** (`1/1` sub-100 nM hit) on an ifenprodil/haloperidol-like 4-aryl-4-hydroxypiperidine scaffold that frequently hits NR2B NMDA, sigma receptors, and hERG potassium channels. Requires target deconvolution of the `20 nM` activity, hERG patch-clamp, and direct NLRP3 ATPase/IL-1beta `IC50`.

### Verdict: UNCERTAIN_NEEDS_DATA
Alert-free `STABLE_BINDER` (`QED 0.71`), requiring identification of its `20 nM` off-target (`CHEMBL1131319`), hERG profiling, and NLRP3 biochemical validation.