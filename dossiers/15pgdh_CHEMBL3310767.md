### Identity & Structural Profile
- **Compound**: `CHEMBL3310767` (`BDBM50047377`, PubChem `CID 118706786`, SMILES `c1ccc(OCc2cc3n(n2)CCCC3NCc2ccncc2)cc1`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking **`-10.024 kcal/mol`**, MD **`STABLE_BINDER`**, engaging cofactor **`NAD302_A`** plus `GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET213_A, PHE185_A, SER138_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **SAR Selectivity Breakthrough**: Substituting the fluorobenzyl/methoxybenzyl ring of `CHEMBL3310763`/`CHEMBL3310765` with a **pyridin-4-ylmethyl** group slashes lipophilicity to **`ALogP = 3.48`** (MW `334.42`, **`0` Ro5**, TPSA `51.97`, **QED `0.75`**, **`PAINS = 0`**, **`beaker_other_alerts = []`**) AND attenuates off-target **mGlu5 activity ~9-fold to `EC50 = 2,570.4 nM`** (`CHEMBL3351812`). Zero hERG hits, `0/3` active PubChem assays, `0` PubMed 15-PGDH hits.
- **Next Validation**: Run human 15-PGDH enzymatic `IC50` (`nM`) alongside CYP3A4/hERG counter-screens (monitoring the pyridin-4-yl heme coordination potential).

### Verdict: PROMISING_NOVEL
Best-in-series lead (`QED 0.75`, `ALogP 3.48`, `PAINS = 0`, `alerts = []`) preserving MD `STABLE_BINDER` `NAD302_A` binding while reducing mGlu5 off-target ~9-fold to `2.57 uM`.