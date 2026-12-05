# Audit IA — `CHEMBL59969` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_CHEMBL59969` (ChEMBL37 · `Catalog`)
- **SMILES** : `Cn1c(=O)cc(Nc2ccc3c(c2)CCC3)[nH]c1=O`
- **InChIKey** : `RUOXYYVSDNJYOI-UHFFFAOYSA-N` · **PubChem CID** : `44304352`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage et dynamique moleculaire (pipeline OpenAgingLab)

- **Cible** : `15pgdh` (`CHEMBL1293255`, structures `9PFL` 1.65 A et `9PFM` 1.88 A, cutoff `-9.74 kcal/mol`, AUROC `0.7679`).
- **Score consensus** : **`-10.323 kcal/mol`** (`-10.407` / `-10.239` kcal/mol, dispersion `0.168 kcal/mol`).
- **Contacts de poche** : `14` contacts dont **`2` polaires** (`ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`).
- **MD GPU** : **`STABLE_BINDER`**, RMSD moyen `1.728 A`, energie d'interaction `-28.05 kcal/mol`.
- **Nouveaute** : Tanimoto max `0.1644` vs actifs 15-PGDH connus.

## 2. Proprietes physicochimiques et alertes structurales (ChEMBL / PubChem)

| Descripteur | Valeur ChEMBL | Valeur PubChem |
|---|---|---|
| Formule / MW | `C14H15N3O2` / `257.29` | `257.29` |
| Lipophilie (`ALogP` / `XLogP`) | `1.31` | `1.8` |
| `TPSA` | `66.89 A^2` | `61.4 A^2` |
| `HBD / HBA / RotB` | `2 / 4 / 2` | `2 / 3 / 2` |
| `QED` / Ro5 violations | `0.85` / `0` | — |
| Alertes structurales ChEMBL | **`0`** (PAINS/Dundee/BMS/MLSMR propres) | — |

Ce profil fragment-like (`MW 257.29`, `ALogP 1.31`) est remarquable : le score d'amarrage (`-10.323 kcal/mol`) et la stabilite en MD (`1.728 A`) ne sont pas gonfles par la lipophilie hydrophobe.

## 3. Pharmacologie connue et analogues (ChEMBL / PubChem live)

L'interrogation de ChEMBL (`/activity.json`, sans filtre d'unite) et PubChem (`CID 44304352`) revele **2 bioactivites** issues de **PMID `10354411`** (*J Med Chem* 1999, `CHEMBL1132233` — *6-Anilinouracil-based inhibitors of Bacillus subtilis DNA polymerase III*) :

- **DNA polymerase III de *Bacillus subtilis*** (`CHEMBL612545`) : **`Ki = 1340.0 nM`** (`1.34 uM`, `pChEMBL 5.87`, `AID 53649`).
- **Activite antibacterienne *B. subtilis*** (`CHEMBL359`) : **`MIC = 5000.0 nM`** (`5.0 uM`, `AID 40801`).

Les analogues proches `CHEMBL64693` (similarite `71.7%`, N3-propyle) et `CHEMBL293604` (similarite `71.1%`, N3-ethyle) confirment cette serie d'anilinouraciles antibacteriens avec des `Ki = 310 nM` (`pChEMBL 6.51`) contre l'enzyme bacterienne (`PMID 10354411`). Aucune activite sur cible humaine, aucune donnee `15-PGDH` ni essai clinique ne sont repertories.

## 4. Justification du verdict (`UNCERTAIN_NEEDS_DATA`)

Points forts notables : absence d'alertes structurales ChEMBL, tres faible lipophilie (`ALogP 1.31`), `QED 0.852`, dispersion inter-conformations faible (`0.168 kcal/mol`), interaction avec `NAD302_A` et validation MD (`STABLE_BINDER`, `1.728 A`). Cependant, deux limites empechent un classement `PROMISING_NOVEL` :
1. **Aucune validation experimentale sur `15-PGDH`**, avec seulement `2` contacts polaires pour un noyau uracile petit (`19` atomes lourds).
2. **Activite publiee sur une cible d'acide nucleique/polymerase bacterienne** (*B. subtilis* Pol III `Ki = 1.34 uM`) sans donnees de selectivite vis-a-vis des ADN polymerases ou enzymes a nucleosides humaines (ex. thymidine phosphorylase / DHODH).

**Recommandation** : Prioriser un test enzymatique `15-PGDH` (NAD+/PGE2) couple a un contre-criblage sur ADN polymerases humaines et cytocompatibilite.