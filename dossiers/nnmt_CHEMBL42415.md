# Audit scientifique — `nnmt_CHEMBL42415`

- **Cible :** NNMT (`Nicotinamide N-methyltransferase`, UniProt `P40261`, `CHEMBL2346486`)
- **Molécule :** `CHEMBL42415` · **PubChem CID :** `44289108`
- **SMILES :** `NC(=O)c1c(C(=O)O)[nH]c2cc(Cl)ccc12`
- **Verdict d'audit :** **`UNCERTAIN_NEEDS_DATA`**

## Score 3D & propriétés physico-chimiques
- **Consensus Vina (`9GVW + 9GVM`, avec `SAH`) :** **`-9,861 kcal/mol`** (`9GVW: -9,639` · `9GVM: -10,083`)
- **Contacts poche :** `14` contacts totaux, `6` polaires (`SER201_A`, `SER213_A`, `ASP197_A`, `TYR204_A`, `ALA168_A`, `ALA198_A`, `ALA247_A`, `ASP167_A`, `LEU164_A`, `TYR203_A`)
- **Nouveauté structurale vs actifs NNMT :** `max_tanimoto = 0,22`
- **Profil RDKit :** `MW = 238,6 Da`, `LogP = 1,62`, `TPSA = 96,2 Å²`, `QED = 0,742`, `SA = 2,22`, `0 PAINS / 0 Brenk`, anion carboxylate `COO⁻` à pH 7,4 (`charge = -1`).

## Analyse Red-Team & risques
1. **Activité hors-cible connue (ChEMBL) :** `CHEMBL42415` (`document_chembl_id = CHEMBL1126381`) est un antagoniste documenté du site glycine du récepteur **NMDA (`CHEMBL330`, `IC50 = 810,0 nM`)**, porté classiquement par son motif acide 6-chloroindole-2-carboxylique (`2-COOH`).
2. **Preuve NNMT :** aucune bioactivité NNMT publiée dans ChEMBL.
3. **Décision :** classé `UNCERTAIN_NEEDS_DATA` pour usage direct ; retenu comme **fragment matrice** en Vague 1 *de novo* pour éliminer le groupe `2-COOH` (responsable de la liaison NMDA) tout en conservant le carboxamide `3-CONH2` mimétique du nicotinamide.
