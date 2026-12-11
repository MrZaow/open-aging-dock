### Identity & Structural Profile
- **Compound**: `CHEMBL264055` (PubChem `CID 44289446`, SMILES `CC(C)(C)c1ccc(C(=O)NC(=O)Nc2cccc(C3CN4CCSC4=N3)c2)cc1`).
- **Target & MD**: NLRP3 (`nlrp3`), consensus docking `-9.695 kcal/mol`, MD `STABLE_BINDER` near `ALA228_A, ARG578_A, ASP662_A, GLN624_A, ILE411_A, LEU628_A, MET661_A, PHE410_A, PHE575_A, PRO352_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Clean Drug-Likeness vs Data Deficit**: MW `422.55`, `ALogP = 4.41`, `0` Ro5, TPSA `73.80`, **QED `0.77`**, `PAINS = 0`, `0` hERG hits, `0/1` active PubChem assay, `0` PubMed NLRP3 links. Unlike its active CF3 sibling `CHEMBL42648` (`100%`), this 4-tert-butyl benzoylurea is inactive on `Heligmosomoides polygyrus` (`0.0%` reduction, `CHEMBL1125904`). Requires recombinant NLRP3 ATPase/IL-1beta `IC50` (`nM`) and mammalian HepG2/tubulin safety checks.

### Verdict: UNCERTAIN_NEEDS_DATA
High-QED (`0.77`) `STABLE_BINDER` inside NLRP3 without anthelmintic readout (`0%`), awaiting experimental NLRP3 efficacy and mammalian safety profiling.