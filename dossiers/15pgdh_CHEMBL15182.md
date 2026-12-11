### Identity & Structural Profile
- **Compound**: `CHEMBL15182` (PubChem `CID 54681505`, SMILES `O=c1cc(-c2cccc(O)c2)oc(O)c1SCc1ccccc1`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking `-9.998 kcal/mol`, MD `STABLE_BINDER` contacting `NAD302_A` plus `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, PHE185_A, PRO183_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Series Comparison**: Phenolic 4-hydroxypyrone sibling (`MW 326.37`, `ALogP 4.01`, `0` Ro5, QED `0.71`, `PAINS = 0`, `0/2` active PubChem assays, `0` PubMed links). However, unlike `CHEMBL14698` (`HIV-1 PR IC50 = 14,160 nM`), `CHEMBL15182` shows ~12-fold stronger off-target **HIV-1 protease `IC50 = 1,190.0 nM`** (`CHEMBL1149949`) and introduces an exposed meta-phenol susceptible to rapid Phase-II UGT glucuronidation/sulfation.

### Verdict: UNCERTAIN_NEEDS_DATA
Inferior off-target selectivity (`1.19 uM` HIV-1 PR) and metabolic phenol liability relative to `CHEMBL14698`/`CHEMBL14342`; only pursue if biochemical 15-PGDH `IC50` demonstrates sub-100 nM superiority.