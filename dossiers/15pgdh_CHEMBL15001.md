### Identity & Structural Profile
- **Compound**: `CHEMBL15001` (PubChem `CID 54681225`, SMILES `Cc1cccc(CSc2c(O)cc(-c3ccccc3)oc2=O)c1`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking **`-10.479 kcal/mol`**, MD **`STABLE_BINDER`**, engaging cofactor **`NAD302_A`** plus `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, PHE185_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Drug-Likeness & Alerts**: MW `324.40`, `ALogP = 4.61`, **`0` Ro5 violations**, TPSA `50.44`, **QED `0.71`**, `PAINS = 0` (`MLSMR:Ester` pyrone lactone flag; tipranavir-like 4-hydroxy-2-pyrone core). Zero hERG records, `0/3` active PubChem assays, `0` PubMed 15-PGDH links.
- **Improved Selectivity**: ChEMBL (`CHEMBL1149949`) shows even weaker off-target **HIV-1 protease `IC50 = 8,540.0 nM`** (~2x cleaner than its para-isomer `CHEMBL14262` at `4,580 nM`).
- **Next Validation**: Test side-by-side with `CHEMBL14262` in human 15-PGDH enzymatic `IC50`, PPB, and VKOR/CYP2C9 counter-screens.

### Verdict: PROMISING_NOVEL
Clean, PAINS-free, Ro5-compliant `STABLE_BINDER` (`QED 0.71`) engaging `NAD302_A` at `-10.479 kcal/mol` with weak `8.54 uM` off-target HIV-1 PR activity and complete 15-PGDH novelty.