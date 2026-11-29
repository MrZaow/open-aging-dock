# Dossier d'audit IA — `CHEMBL114644` sur `15-PGDH` (`HPGD`)

- **Identifiant interne** : `15pgdh_CHEMBL114644`
- **Cible** : `15-PGDH` (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
- **Molécule** : `CHEMBL114644` (ChEMBL 37 — indazole–propargyl–4-benzylpipéridine, **série A** de la [note de méthode](_NOTE_METHODE_series_recurrentes.md))
- **SMILES** : `C(#Cc1ccc2[nH]ncc2c1)CN1CCC(Cc2ccccc2)CC1`
- **Verdict d'audit IA** : **`REJECTED_CLINICAL_SAFETY`** *(triple activité CNS nanomolaire : NMDA NR2B `11 nM`, Sigma-2 `11 nM`, Sigma-1 `26 nM`)*

---

## 1. Scores & contacts 3D

- **Affinité consensus** : `-10,921 kcal/mol` (seuil : `-9,74`) — `9PFL` : `-11,135` | `9PFM` : `-10,708`
- **Nouveauté** : Tanimoto max = **`0,1481`** (excellente en apparence) | **`QED = 0,7399`** (`MW = 329,45`, `cLogP = 3,87`)
- **Contacts** : `18` résidus dont **`1`** polaire — `ALA140_A`, `ASN95_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `LEU191_A`, `NAD302_A`, `PHE185_A`
- **Soumis par** : `MacBook-Air-de-Robin`

## 2. Bibliographie PubMed & ChEMBL

- **Lien `CHEMBL114644` ↔ `HPGD` sur PubMed** : **0 publication**.
- **Activités annotées** (`8` mesures / `6` cibles) :

  | Cible | Organisme | Affinité |
  |---|---|---|
  | **NMDA NR2B** (`GluN2B`) | *Homo sapiens* | **`Ki = 11 nM`** |
  | **Récepteur Sigma-2** | *Rattus norvegicus* | **`Ki = 11 nM`** |
  | **Récepteur Sigma-1** | *Cavia porcellus* | **`Ki = 26 nM`** |
  | NMDA NR1 / GRIN1-GRIN2B | *Homo sapiens* | `IC50 = 380 nM` |

## 3. Justification (`REJECTED_CLINICAL_SAFETY`)

1. **Trois cibles centrales sous les `30 nM`.** Ce n'est pas une liabilité ponctuelle mais un profil polypharmacologique CNS complet. Le précédent interne `15pgdh_BROAD_03804` a été rejeté sur exactement ce motif (5-HT2A `7,5 nM`, Sigma-2 `8,2 nM`).
2. **Le meilleur score de nouveauté du lot (`0,1481`) est trompeur** : il illustre précisément la zone aveugle décrite dans la note de méthode — nouveauté mesurée contre les actifs `15-PGDH` uniquement, alors que le composé est un ligand NR2B publié et caractérisé.
3. **`1` seul contact polaire sur `18`**.

- **Référence ChEMBL** : https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL114644
