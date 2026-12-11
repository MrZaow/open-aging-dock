### Identity & Structural Profile
- **Compound**: `CHEMBL3310763` (`BDBM50047397`, PubChem `CID 118706782`, SMILES `Fc1ccc(CNC2CCCn3nc(COc4ccccc4)cc32)cc1`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking `-10.383 kcal/mol`, MD **`STABLE_BINDER`**, contacting **`NAD302_A`** plus `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Clean Scaffold & CNS Off-Target**: MW `351.43`, `ALogP = 4.23`, `0` Ro5 violations, TPSA `39.08`, QED `0.72`, `PAINS = 0`, `beaker_other_alerts = []`, `0` hERG hits, `0/3` active PubChem assays, `0` PubMed 15-PGDH hits. However, ChEMBL (`CHEMBL3351812`) records **`Metabotropic glutamate receptor 5 (mGlu5) EC50 = 316.0 nM`** with low TPSA (`39.08 A^2`) favoring BBB penetration. Because CNS mGlu5 agonism/PAM activity can provoke excitotoxicity or neuropsychiatric effects, biochemical 15-PGDH `IC50` and mGlu5 counter-screen / polar peripherally-restricted SAR are needed.

### Verdict: UNCERTAIN_NEEDS_DATA
Zero structural alerts and strong `STABLE_BINDER` `NAD302_A` pose, limited by `316 nM` mGlu5 CNS activity and low TPSA (`39.08`); needs enzymatic 15-PGDH assay and peripheral selectivity.