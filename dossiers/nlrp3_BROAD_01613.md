### Identity & Docking Context
- **Compound**: endo-IWR-1 (`BROAD_01613`, `CHEMBL5308386`, PubChem `CID 44483163`, CAS `1127442-82-3`, SMILES `O=C(Nc1cccc2cccnc12)c1ccc(N2C(=O)[C@@H]3[C@H](C2=O)[C@@H]2C=C[C@H]3C2)cc1`)
- **Target**: NLRP3 (`nlrp3`), consensus docking `-10.267 kcal/mol` near `ALA227_A, ALA228_A, ARG578_A, GLN624_A, GLU629_A, ILE411_A, LEU628_A, MET408_A, MET661_A, PHE575_A`.

### Live ChEMBL, PubChem & Literature Evidence
- **Physicochemical & Structural Profile**: Freebase MW `409.45`, `ALogP = 3.80`, `0` Ro5 violations, TPSA `79.37`, QED `0.53`. Beaker PAINS `0`, but flags **Dundee:phthalimide**, **Dundee:isolated alkene**, and `MLSMR:vinyl michael acceptor1` around the norbornene-dicarboximide scaffold.
- **Target & Toxicity Liabilities**: `endo-IWR-1` (`IWR-1-endo`, `CHEBI:62882`) is a classic **Tankyrase (TNKS1/TNKS2) / canonical Wnt-beta-catenin inhibitor** stabilizing Axin to drive beta-catenin degradation; ChEMBL `CHEMBL4808148` also notes `56.25%` HDAC6 inhibition (`0/252` active PubChem assays, `0` PubMed NLRP3 links). Because Wnt signaling is essential for intestinal stem-cell crypt maintenance, systemic tankyrase inhibitors trigger severe dose-limiting **gastrointestinal crypt/mucosal toxicity** and weight loss in preclinical studies.

### Verdict: REJECTED_CLINICAL_SAFETY
Systemic Wnt/tankyrase blockade causes mechanism-based intestinal crypt toxicity, compounded by HDAC6 off-target activity (`56.25%`) and norbornene-imide structural alerts (`Dundee:phthalimide`, `Dundee:isolated alkene`).