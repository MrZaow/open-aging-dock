# Audit scientifique — `nnmt_NNMT_W1_04`

- **Cible :** NNMT (`Nicotinamide N-methyltransferase`, UniProt `P40261`, `CHEMBL2346486`)
- **Design AI De Novo :** `NNMT_W1_04` · **PubChem CID :** `0` (molécule inédite sans `2-COOH` NMDA)
- **SMILES :** `COc1ccc2c(C(=O)N)c(C)[nH]c2c1`
- **Verdict d'audit :** **`PROMISING_NOVEL`**

## Validation 3D & propriétés physico-chimiques
- **Consensus Vina (`9GVW + 9GVM`, avec `SAH`) :** **`-8.736 kcal/mol`** (`9GVW: -8.751` · `9GVM: -8.720`)
- **Contacts poche :** `13` contacts totaux, `5` polaires (ALA168_A, ALA198_A, ALA247_A, ASP167_A, ASP197_A, LEU164_A, SER201_A, SER213_A, TYR203_A, TYR204_A)
- **Nouveauté structurale vs actifs ChEMBL NNMT :** `max_tanimoto = 0.2979`
- **Profil RDKit :** `MW = 204.23 Da`, `LogP = 1.58`, `TPSA = 68.11 Å²`, `QED = 0.7794`, `SA = 2.03`, `0 PAINS / 0 Brenk`, charge `0` à pH 7,4 (`neutre`).

## Rationale scientifique
- Conçu autour du noyau 3-carbamoyl-indole identifié sur `CHEMBL42415`, en supprimant le groupe acide `2-COOH` responsable de la liaison hors-cible au site glycine du récepteur NMDA (`CHEMBL330`).
- Franchit nettement le seuil aveugle NNMT (`-8,45 kcal/mol`, `AUROC = 0,8320`) sous forme neutre, sans alerte structurale, prêt pour la validation MD 310 K automatique.
