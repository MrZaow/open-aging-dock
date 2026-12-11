### Identity & Structural Profile
- **Compound**: `CHEMBL3310764` (`BDBM50047392`, PubChem `CID 118706783`, SMILES `Clc1ccc(CNC2CCCn3nc(COc4ccccc4)cc32)cc1`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking `-9.961 kcal/mol`, MD `STABLE_BINDER` contacting **`NAD302_A`** plus `ALA140_A, ASN95_A, GLN148_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Clean Chemistry vs mGlu5 Off-Target**: MW `367.88`, `ALogP = 4.74`, `0` Ro5, TPSA `39.08`, QED `0.68`, `PAINS = 0`, `beaker_other_alerts = []`, `0/3` active PubChem assays, `0` PubMed links. ChEMBL (`CHEMBL3351812`) shows **`mGlu5 EC50 = 630.96 nM`** — cleaner than `CHEMBL3310763` (`316 nM`), yet less selective and more lipophilic than pyridylmethyl analog `CHEMBL3310767` (`mGlu5 2,570 nM`, `ALogP 3.48`). Requires direct 15-PGDH `IC50` and CNS counter-screen.

### Verdict: UNCERTAIN_NEEDS_DATA
Alert-free `STABLE_BINDER` onto `NAD302_A`, but `631 nM` CNS mGlu5 potency and `ALogP 4.74` make `CHEMBL3310767` preferable pending enzymatic 15-PGDH SAR.