### Identity & Structural Profile
- **Compound**: `CHEMBL14698` (PubChem `CID 54681279`, SMILES `Cc1ccccc1-c1cc(O)c(SCc2ccccc2)c(=O)o1`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking **`-10.171 kcal/mol`**, MD **`STABLE_BINDER`**, engaging cofactor **`NAD302_A`** plus `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Drug-Likeness & Best Series Selectivity**: MW `324.40`, `ALogP = 4.61`, **`0` Ro5 violations**, TPSA `50.44`, **QED `0.71`**, `PAINS = 0`, `0` hERG hits, `0/2` active PubChem assays, `0` PubMed 15-PGDH hits. Crucially, the ortho-methyl dihedral twist cuts off-target **HIV-1 protease activity to `IC50 = 14,160.0 nM`** (`CHEMBL1149949`) — >3-fold cleaner than para-tolyl `CHEMBL14262` (`4,580 nM`) and >4-fold cleaner than `CHEMBL14342` (`3,420 nM`).
- **Next Validation**: Run human 15-PGDH enzymatic `IC50` side-by-side with `CHEMBL14342`/`CHEMBL15001` plus PPB/VKOR/CYP2C9 counter-screen.

### Verdict: PROMISING_NOVEL
Cleanest off-target selectivity (`HIV-1 PR 14.16 uM`) in the `STABLE_BINDER` 4-hydroxy-2-pyrone `NAD302_A` series (`QED 0.71`, `0` Ro5, `PAINS = 0`).