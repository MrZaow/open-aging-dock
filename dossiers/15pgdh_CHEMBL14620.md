### Identity & Structural Profile
- **Compound**: `CHEMBL14620` (`BDBM50287017`, PubChem `CID 54681395`, SMILES `O=c1cc(-c2ccccc2O)oc(O)c1SCc1ccccc1`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking `-9.835 kcal/mol`, MD `STABLE_BINDER` contacting **`NAD302_A`** plus `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, MET143_A, PHE185_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Matched-Pair Series Comparison**: Ortho-phenol regioisomer (`MW 326.37`, `ALogP 4.01`, `0` Ro5, QED `0.71`, `PAINS = 0`, `0/2` active PubChem assays, `0` PubMed 15-PGDH links). ChEMBL (`CHEMBL1149949`) shows **HIV-1 protease `IC50 = 6,000.0 nM`** — ~9-fold weaker off-target than meta-phenol `CHEMBL15182` (`1,190 nM`) and para-phenol `CHEMBL14692` (`690 nM`), consistent with ortho-phenol intramolecular H-bonding. Still carries potential phenolic UGT glucuronidation vs `CHEMBL14698`/`CHEMBL14342`.

### Verdict: UNCERTAIN_NEEDS_DATA
Best-behaved phenolic analog (`HIV-1 PR 6.0 uM`) in the 4-hydroxypyrone `STABLE_BINDER` series; evaluate hepatocyte UGT stability alongside recombinant 15-PGDH `IC50` behind `CHEMBL14698`/`CHEMBL14342`.