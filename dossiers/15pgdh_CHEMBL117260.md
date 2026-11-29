# Dossier d'audit IA — `CHEMBL117260` sur `15-PGDH` (`HPGD`)

- **Identifiant interne** : `15pgdh_CHEMBL117260`
- **Cible** : `15-PGDH` (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
- **Molécule** : `CHEMBL117260` (ChEMBL 37 — benzimidazolone–propargyl–4-benzylpipéridine, **série A** de la [note de méthode](_NOTE_METHODE_series_recurrentes.md))
- **SMILES** : `Oc1nc2cc(C#CCN3CCC(Cc4ccccc4)CC3)ccc2[nH]1`
- **Verdict d'audit IA** : **`REJECTED_CLINICAL_SAFETY`** *(antagoniste NMDA à `5,3 nM` — l'hors-cible le plus puissant de toute la file auditée)*

---

## 1. Scores & contacts 3D

- **Affinité consensus** : `-10,811 kcal/mol` (seuil : `-9,74`) — `9PFL` : `-11,056` | `9PFM` : `-10,566`
- **Nouveauté** : Tanimoto max = `0,1818` | **`QED = 0,7136`** (`MW = 345,45`, `cLogP = 3,57`)
- **Contacts** : `19` résidus dont **`1`** polaire — `ALA140_A`, `ASN95_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `LEU191_A`, `MET143_A`, `NAD302_A`
- **Soumis par** : `MacBook-Air-de-Robin`

## 2. Bibliographie PubMed & ChEMBL

- **Lien `CHEMBL117260` ↔ `HPGD` sur PubMed** : **0 publication**.
- **Activités annotées** (`8` mesures / `5` cibles) :

  | Cible | Organisme | Affinité |
  |---|---|---|
  | **NMDA NR1** (`GluN1`) | *Homo sapiens* | **`IC50 = 5,3 nM`** |
  | Récepteur adrénergique α1 | *Rattus norvegicus* | `IC50 = 500 nM` |
  | Récepteur dopaminergique D2 | *Rattus norvegicus* | `IC50 = 2 600 nM` |

## 3. Justification (`REJECTED_CLINICAL_SAFETY`)

1. **`IC50 = 5,3 nM` sur NMDA** : la puissance hors-cible la plus élevée rencontrée dans cette file. Un antagoniste NMDA à cette concentration produit sédation, troubles cognitifs et effets dissociatifs — rédhibitoire pour une prévention chronique chez le sujet âgé.
2. **Polypharmacologie CNS additionnelle** : α1-adrénergique à `500 nM` ajoute un risque d'hypotension orthostatique, donc de chutes, dans la population même que vise une stratégie anti-sarcopénie.
3. **`1` seul contact polaire sur `19`** : liaison quasi exclusivement hydrophobe, profil d'artefact (voir note de méthode, §3).

- **Référence ChEMBL** : https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL117260
