# Dossier d'audit IA — `CHEMBL19404` sur `15-PGDH` (`HPGD`)

- **Identifiant interne** : `15pgdh_CHEMBL19404`
- **Cible** : `15-PGDH` (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
- **Molécule** : `CHEMBL19404` (ChEMBL 37 — méthoxy-benzimidazolone–propargyl–4-(4-fluorobenzyl)pipéridine, **série A** de la [note de méthode](_NOTE_METHODE_series_recurrentes.md))
- **SMILES** : `COc1cc2[nH]c(O)nc2cc1C#CCN1CCC(Cc2ccc(F)cc2)CC1`
- **Verdict d'audit IA** : **`REJECTED_CLINICAL_SAFETY`** *(antagoniste NMDA GluN1/GluN2B à `9 nM`)*

---

## 1. Scores & contacts 3D

- **Affinité consensus** : `-10,934 kcal/mol` (seuil : `-9,74`) — `9PFL` : `-10,705` | `9PFM` : `-11,163`
- **Nouveauté** : Tanimoto max = `0,1935` | `QED = 0,6635` (`MW = 393,46`, `cLogP = 3,72`)
- **Contacts** : `17` résidus dont **`1`** polaire — `ALA140_A`, `ASN95_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `LEU139_A`, `LEU191_A`, `MET143_A`, `NAD301_A`, `PHE185_A`
- **Soumis par** : `MacBook-Air-de-Robin`

## 2. Bibliographie PubMed & ChEMBL

- **Lien `CHEMBL19404` ↔ `HPGD` sur PubMed** : **0 publication**.
- **Activités annotées** (`3` mesures / `2` cibles) :

  | Cible | Organisme | Affinité |
  |---|---|---|
  | **Récepteur NMDA GluN1/GluN2B** | *Rattus norvegicus* | **`IC50 = 9 nM`** |

## 3. Justification (`REJECTED_CLINICAL_SAFETY`)

1. **Antagoniste NR2B nanomolaire (`9 nM`)** : même raisonnement que pour `CHEMBL117260` et `CHEMBL124873`. L'activité sur la cible n'est qu'un score de docking non mesuré, tandis que l'activité centrale est documentée expérimentalement à `9 nM` — aucun schéma posologique ne permettrait d'atteindre l'une sans saturer l'autre.
2. **`QED = 0,6635`**, le plus faible de la série A : profil *drug-like* déjà dégradé avant toute optimisation.
3. **`1` seul contact polaire sur `17`**.

- **Référence ChEMBL** : https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL19404
