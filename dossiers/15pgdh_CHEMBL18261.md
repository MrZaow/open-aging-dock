### Identity & Structural Profile
- **Compound**: `CHEMBL18261` (PubChem `CID 135352`, CAS `85303-83-9`, SMILES `CCc1ccccc1-c1n[nH]c(-c2cccc(F)c2)n1`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking `-9.906 kcal/mol`, MD `STABLE_BINDER` contacting **`NAD302_A`** plus `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Drug-Likeness vs Unresolved In Vivo Potency**: Structurally clean diaryltriazole (`MW 267.31`, `ALogP = 3.84`, `0` Ro5, **QED `0.78`**, `PAINS = 0`, `beaker_other_alerts = []`, `0/2` active PubChem assays, `0` PubMed 15-PGDH links). However, ChEMBL `non_nm_activities` (`CHEMBL1122496`) documents strong in vivo systemic potency in **`Cricetinae gen. sp.` (`ED50 = 0.4 mg/kg` and `5.0 mg/kg`)** without curated molecular target or toxicological annotation. Requires target/safety deconvolution of that `0.4 mg/kg` in vivo effect alongside enzymatic 15-PGDH `IC50` (`nM`).

### Verdict: UNCERTAIN_NEEDS_DATA
Clean scaffold (`QED 0.78`) with `STABLE_BINDER` `NAD302_A` pose, but potent `0.4 mg/kg` in vivo mammalian activity (`CHEMBL1122496`) requires safety/mechanism verification first.