### Identity & Structural Profile
- **Compound**: `CHEMBL25730` (`BDBM50034468`, PubChem `CID 10021240`, SMILES `Cc1noc(NS(=O)(=O)c2ccc(NCc3ccccc3)cc2)c1C`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking **`-9.782 kcal/mol`**, MD **`STABLE_BINDER`**, contacting cofactor **`NAD302_A`** plus `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Scaffold Improvement Over Naphthalene Siblings**: Replacing the acetamidonaphthalene core (`CHEMBL28751`/`26252`/`27187`) with a `4-(benzylamino)benzenesulfonamide` gives MW `357.44`, `ALogP = 3.70`, `0` Ro5, TPSA `84.23`, **QED `0.70`**, `PAINS = 0`, `0` hERG hits, `0/4` active PubChem assays, `0` PubMed 15-PGDH hits — AND weakens **Endothelin-1 receptor activity ~7-11x to `IC50 = 9,800.0 nM`** (`rabbit Kb = 100,000.0 nM`, `CHEMBL1128709`/`1127313`).
- **Next Validation**: Run human 15-PGDH enzymatic `IC50` (`nM`) and monitor N-debenzylation / Ames profile of the p-aminobenzenesulfonamide moiety.

### Verdict: PROMISING_NOVEL
Best selectivity (`ET-1 9.8 uM`, `Kb 100 uM`) and naphthalene-free scaffold in the dimethylisoxazole sulfonamide series, retaining `STABLE_BINDER` engagement on `NAD302_A`.