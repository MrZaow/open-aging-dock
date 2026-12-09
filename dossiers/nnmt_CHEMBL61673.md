# Audit scientifique — `nnmt_CHEMBL61673`

- **Cible :** NNMT (`Nicotinamide N-methyltransferase`, UniProt `P40261`, `CHEMBL2346486`)
- **Molécule :** `CHEMBL61673` · **PubChem CID :** `486250`
- **SMILES :** `C[C@H]1Cc2c(C(=O)O)ccc(O)c2C(=O)O1`
- **Verdict d'audit :** **`REJECTED_CLINICAL_SAFETY`**

## Score 3D & propriétés physico-chimiques
- **Consensus Vina (`9GVW + 9GVM`, avec `SAH`) :** **`-9,126 kcal/mol`** (contact avec `SAH301_A`, `SER201_A`, `TYR204_A`)
- **Nouveauté structurale :** `max_tanimoto = 0,2364`
- **Profil RDKit :** `MW = 222,2 Da`, `LogP = 1,19`, `TPSA = 83,8 Å²`, `QED = 0,697`, `SA = 2,87`.

## Motif du rejet (`CHEMBL1133881`)
- Bioactivités ChEMBL documentées montrant une **cytotoxicité cellulaire non sélective** à faible µg/mL :
  - Lignées humaines **KB (`CHEMBL398`, `IC50 = 3,0 ug.mL-1`)**
  - Lignée **BC1 (`CHEMBL614277`, `IC50 = 3,0 ug.mL-1`)**
  - ***Plasmodium falciparum* (`CHEMBL364`, `IC50 = 4,0 ug.mL-1`)**
- Une molécule cytotoxique intrinsèque est incompatible avec une indication géroprotectrice / longévité chronique → **rejetée (`REJECTED_CLINICAL_SAFETY`)**.
