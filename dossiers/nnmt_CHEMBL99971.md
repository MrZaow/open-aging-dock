# Audit scientifique — `nnmt_CHEMBL99971`

- **Cible :** NNMT (`Nicotinamide N-methyltransferase`, UniProt `P40261`, `CHEMBL2346486`)
- **Molécule :** `CHEMBL99971` · **PubChem CID :** `10988114`
- **SMILES :** `O=C(O)c1ccc2c(C(=O)O)c(O)ccc2c1`
- **Verdict d'audit :** **`UNCERTAIN_NEEDS_DATA`**

## Score 3D & propriétés physico-chimiques
- **Consensus Vina (`9GVW + 9GVM`, avec `SAH`) :** **`-9,157 kcal/mol`**
- **Nouveauté structurale vs actifs NNMT :** `max_tanimoto = 0,2045`
- **Profil RDKit :** `MW = 232,2 Da`, `LogP = 1,94`, `TPSA = 94,8 Å²`, `QED = 0,735`, `SA = 1,94`, `0 PAINS / 0 Brenk`, di-anion carboxylate à pH 7,4 (`formal_charge = -2`).

## Analyse Red-Team & risques
1. **Profil ChEMBL :** 1 seule mesure reportée dans ChEMBL (`CHEMBL1134573`), inactive sur **PTP1B (`CHEMBL335`, `IC50 = 12 000 000 nM` = 12 mM)**. Aucune toxicité ni cible parasite majeure documentée.
2. **Limite PK :** présence de deux acides carboxyliques (`formal_charge = -2` à pH 7,4), ce qui pénalise fortement la perméabilité membranaire passive pour une cible intracellulaire comme NNMT (nécessiterait une forme mononeutre/ester prodrogue).
3. **Décision :** classé `UNCERTAIN_NEEDS_DATA` malgré un score propre et une bonne nouveauté.
