### Identity & Structural Profile
- **Compound**: `CHEMBL27065` (`BDBM50034446`, PubChem `CID 10357554`, SMILES `Cc1noc(NS(=O)(=O)c2cccc3ccccc23)c1C`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking `-10.185 kcal/mol`, MD **`MARGINAL_BINDER`** near `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET213_A, NAD301_A, PHE185_A, PRO183_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Marginal MD & ET-1 Off-Target**: Unsubstituted naphthalene-1-sulfonamide in the isoxazole series (`MW 302.36`, `ALogP = 3.25`, `0` Ro5, **QED `0.81`**, `PAINS = 0`, `0/6` active PubChem assays, `0` PubMed 15-PGDH links). ChEMBL (`CHEMBL1129771`, `CHEMBL1128243`) proves **sub-micromolar `Endothelin-1 receptor IC50 = 440.0 nM`** (`ET-B IC50 = 49,000 nM`) — ~22x stronger off-target than `PROMISING_NOVEL` `CHEMBL25730` (`9,800 nM`) — paired with weaker `MARGINAL_BINDER` MD stability.

### Verdict: UNCERTAIN_NEEDS_DATA
Inferior MD stability (`MARGINAL_BINDER`) and `440 nM` Endothelin-1 off-target potency vs `CHEMBL25730`; deprioritize behind `CHEMBL25730`.