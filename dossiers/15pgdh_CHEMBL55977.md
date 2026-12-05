# Audit IA — `CHEMBL55977` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_CHEMBL55977` (ChEMBL37 · `Catalog`)
- **SMILES** : `O=C1NC(=O)C(Cc2ccc3c(c2)CCC(Cc2ccccc2)O3)S1`
- **InChIKey** : `MVDXXGIBARMXSA-UHFFFAOYSA-N` · **PubChem CID** : `60303`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage (pipeline OpenAgingLab)

- **Cible** : `15pgdh` (`CHEMBL1293255`, `9PFL`/`9PFM`, cutoff `-9.74 kcal/mol`).
- **Score consensus** : **`-10.288 kcal/mol`** (`-10.388` / `-10.189` kcal/mol, dispersion `0.199 kcal/mol`).
- **Contacts de poche** : `15` contacts dont `2` polaires (`ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, MET213_A, NAD302_A`).
- **MD GPU** : non executee (`null`). Tanimoto max `0.2568`.

## 2. Proprietes physicochimiques et alertes structurales (ChEMBL / PubChem)

| Descripteur | Valeur ChEMBL | Valeur PubChem |
|---|---|---|
| Formule / MW | `C20H19NO3S` / `353.44` | `353.4` |
| Lipophilie (`ALogP` / `XLogP`) | `3.52` | `4.4` |
| `TPSA` / `RotB` | `55.40 A^2` / `4` | `80.7 A^2` / `4` |
| `HBD / HBA` / `QED` | `1 / 4 / 0.91` | `1 / 4` |
| Alertes structurales ChEMBL | **`1` alerte** : `thioester` (Dundee, motif TZD `SC=O`) | — |

## 3. Pharmacologie connue : racemate de l'Englitazone (ChEMBL / PubChem live)

`CHEMBL55977` est la forme racemique de l'**Englitazone** (`CHEMBL17669`, `max_phase = 2.0`, sel sodique `CHEMBL3989578`, similarite 2D `100%`), une **thiazolidinedione (TZD)** hypoglycemiante :
- **Activites directes de `CHEMBL55977`** (PMID `1588563`, *J Med Chem* 1992 ; PMID `1992133`, *J Med Chem* 1991) : normalisation glycemique in vivo chez la souris ob/ob (`91%` a `25 mg/kg`, `70%` a `10 mg/kg`, `48%` a `5 mg/kg` per os) et stimulation `GT` en adipocytes `3T3-L1` (`1.48x` a `30 uM`).
- **Enantiomere clinique `CHEMBL17669` (`ENGLITAZONE`, Phase 2)** : agoniste **PPARgamma humain (`CHEMBL235`)** avec **`EC50 = 1000.0 nM`** (`1.0 uM`, `pChEMBL 6.00`, `CHEMBL3046024`) et `EC50 = 13000 nM` sur PPARgamma murin (`CHEMBL1129472`), et normalisation glycemique in vivo a `5-25 mg/kg`.

## 4. Justification du verdict (`UNCERTAIN_NEEDS_DATA`)

Bien que le profil physicochimique soit equilibre (`QED 0.91`, `ALogP 3.52`, faible dispersion `0.199 kcal/mol`), ce candidat souleve des reserves importantes :
1. **Classe TZD / agonisme PPARgamma (`EC50 = 1.0 uM` pour l'enantiomere Phase 2 non approuve)** : les TZD induisent une retention hydrosodee/oedeme, un risque d'insuffisance cardiaque, une prise de poids et une **perte osseuse / adipogenese medullaire** antagoniste aux objectifs de sante musculo-squelettique en geroscience.
2. **Alerte `thioester` (Dundee) sur l'anneau thiazolidine-2,4-dione** et racemate non resolu (le TZD en C5 est epimerisable in vivo).
3. **Ancrage polaire limite (`2` contacts polaires)**, pas de MD GPU et aucune donnee `15-PGDH`.

**Recommandation** : Ne pas retenir en tete de serie sans verification enzymatique `15-PGDH` et dissociation complete de l'activite PPARgamma (remplacement du noyau TZD par un bioisostere non-PPAR).