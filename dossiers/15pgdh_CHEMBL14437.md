### Identity & Structural Profile
- **Compound**: `CHEMBL14437` (`BDBM50287038`, PubChem `CID 54681477`, SMILES `Cc1cc(-c2cc(O)c(SCc3ccccc3)c(=O)o2)cc(C)c1O`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking `-9.888 kcal/mol`, MD `STABLE_BINDER` near `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, MET213_A` (lacks `NAD302_A` contact).

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Off-Target Selectivity & Series Ranking**: MW `354.43`, `ALogP = 4.63`, `0` Ro5, QED `0.67`, `PAINS = 0`, `0/2` active PubChem assays, `0` PubMed 15-PGDH links. ChEMBL (`CHEMBL1149949`) documents potent **`HIV-1 protease IC50 = 250.0 nM`** (>56x worse off-target potency than ortho-tolyl `CHEMBL14698` at `14,160 nM`), alongside a hindered dimethylphenol ring and absence of `NAD302_A` contact.

### Verdict: UNCERTAIN_NEEDS_DATA
Deprioritized behind `CHEMBL14698`/`CHEMBL14342`/`CHEMBL15001` due to `250 nM` HIV-1 PR off-target potency, phenol conjugation liability, and missing `NAD302_A` engagement.