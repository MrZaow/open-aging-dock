### Identity & Structural Profile
- **Compound**: `CHEMBL17961` (PubChem `CID 14302397`, SMILES `O=S(=O)(NCCc1cccc(OCc2ccc3ccccc3n2)c1)C(F)(F)F`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking `-9.857 kcal/mol`, MD `STABLE_BINDER` near `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A` (lacks direct `NAD302_A` contact).

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Series & Bioisostere Comparison**: N-phenethyl triflamide homolog of `CHEMBL17809` (`MW 410.42`, `ALogP = 3.80`, `0` Ro5, QED `0.64`, `PAINS = 0`, `0/2` active PubChem assays, `0` PubMed 15-PGDH links). ChEMBL (`CHEMBL1124479`) shows weak **CysLT1 inhibition (`14.0%`)**, leaving minimal receptor off-targets; however, the aliphatic ethyl-linker raises triflamide pKa (`~9-10`, neutral at physiological pH vs acidic aryl-triflamide `CHEMBL17809`) and misses `NAD302_A`.

### Verdict: UNCERTAIN_NEEDS_DATA
Clean ChEMBL selectivity (`14%` CysLT1), but requires enzymatic 15-PGDH `IC50` testing vs acidic aryl-triflamide `CHEMBL17809` to assess SAR necessity of acidic ionization.