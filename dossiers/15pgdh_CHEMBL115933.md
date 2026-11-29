# Dossier d'audit IA — `CHEMBL115933` sur `15-PGDH` (`HPGD`)

- **Identifiant interne** : `15pgdh_CHEMBL115933`
- **Cible** : `15-PGDH` (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
- **Molécule** : `CHEMBL115933` (ChEMBL 37 — biphényl-acétamide de 3-cyclopropylpyrazol-5-amine, **série B** de la [note de méthode](_NOTE_METHODE_series_recurrentes.md))
- **SMILES** : `O=C(Cc1ccc(-c2ccccc2)cc1)Nc1cc(C2CC2)[nH]n1`
- **Verdict d'audit IA** : **`REJECTED_CLINICAL_SAFETY`** *(inhibiteur CDK2 à `56 nM`, cytotoxique A2780 `111 nM`)*

---

## 1. Scores & contacts 3D

- **Affinité consensus** : `-10,868 kcal/mol` (seuil : `-9,74`) — `9PFL` : `-11,090` | `9PFM` : `-10,646`
- **Nouveauté** : Tanimoto max = `0,2424` | **`QED = 0,7429`** (meilleur QED du second lot, `MW = 317,39`, `cLogP = 4,14`)
- **Contacts** : `15` résidus dont **`3`** polaires — `ASN95_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `LEU191_A`, `NAD302_A`, `PHE185_A`, `SER138_A`
- **Soumis par** : `MacBook-Air-de-Robin`

## 2. Bibliographie PubMed & ChEMBL

- **Lien `CHEMBL115933` ↔ `HPGD` sur PubMed** : **0 publication**.
- **Activités annotées** (`14` mesures / `8` cibles) — le composé le mieux caractérisé du lot :

  | Cible | Système | Affinité |
  |---|---|---|
  | **CDK2 / cycline A** | enzymatique | **`IC50 = 56 nM`** |
  | **A2780** (carcinome ovarien) | cellulaire | **`IC50 = 111 nM`** |
  | CDK12 | enzymatique | mesures sans valeur exploitable |
  | Cytochrome **CYP3A4** | ADMET | `IC50 = 20 000 nM` (propre) |
  | Canal **hERG** (`KCNH2`) | ADMET | `IC50 = 30 000 nM` (propre) |

## 3. Justification (`REJECTED_CLINICAL_SAFETY`)

1. **Activité CDK2 confirmée à `56 nM` avec traduction cellulaire (`111 nM`)** — la cytotoxicité est plus marquée que celle de son analogue `CHEMBL114718` malgré une puissance enzymatique plus faible. Même incompatibilité de fond avec un objectif de régénération tissulaire.
2. **Profil ADMET par ailleurs propre.** hERG à `30 µM` et CYP3A4 à `20 µM` sont de bons chiffres : le problème de ce composé n'est pas sa sécurité générique mais son mécanisme d'action principal.
3. **Observation utile pour la conception** : au sein de la série B, l'ajout du fluor en méta (`CHEMBL114718`) multiplie la puissance CDK2 par 14 (`56` → `4 nM`). La relation structure-activité est donc raide sur cette position — un analogue conçu pour `15-PGDH` devra impérativement casser cette interaction de charnière ATP.

- **Référence ChEMBL** : https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL115933
