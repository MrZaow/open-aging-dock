# Dossier d'audit IA — `CHEMBL114718` sur `15-PGDH` (`HPGD`)

- **Identifiant interne** : `15pgdh_CHEMBL114718`
- **Cible** : `15-PGDH` (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
- **Molécule** : `CHEMBL114718` (ChEMBL 37 — biphényl-acétamide de 3-cyclopropylpyrazol-5-amine, **série B** de la [note de méthode](_NOTE_METHODE_series_recurrentes.md))
- **SMILES** : `O=C(Cc1ccc(-c2cccc(F)c2)cc1)Nc1cc(C2CC2)[nH]n1`
- **Verdict d'audit IA** : **`REJECTED_CLINICAL_SAFETY`** *(inhibiteur CDK2/cycline A à `4 nM`, cytotoxique en cellule entière)*

---

## 1. Scores & contacts 3D

- **Affinité consensus** : `-10,954 kcal/mol` (seuil : `-9,74`) — `9PFL` : `-11,177` | `9PFM` : `-10,730`
- **Nouveauté** : Tanimoto max = `0,1892` | `QED = 0,7312` (`MW = 335,38`, `cLogP = 4,27`)
- **Contacts** : `14` résidus dont **`5`** contacts polaires — le meilleur ancrage polaire du lot — `ASN95_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `NAD302_A`, `PHE185_A`, `SER138_A`, `THR246_A`
- **Soumis par** : `MacBook-Air-de-Robin`

## 2. Bibliographie PubMed & ChEMBL

- **Lien `CHEMBL114718` ↔ `HPGD` sur PubMed** : **0 publication**.
- **Activités annotées** (`2` mesures / `2` cibles) :

  | Cible | Système | Affinité |
  |---|---|---|
  | **CDK2 / cycline A** | enzymatique, *H. sapiens* | **`IC50 = 4 nM`** |
  | **A2780** (carcinome ovarien) | cellulaire | **`IC50 = 182 nM`** |

## 3. Justification (`REJECTED_CLINICAL_SAFETY`)

1. **Inhibiteur CDK2 à `4 nM` avec cytotoxicité confirmée en cellule entière (`182 nM`).** L'inhibition de la transition G1/S frappe les tissus à renouvellement rapide — moelle, épithélium intestinal — c'est-à-dire exactement les compartiments qu'une stratégie `15-PGDH` cherche à stimuler.
2. **Antagonisme mécanistique direct** : élever la PGE2 pour favoriser la prolifération des cellules souches tout en bloquant CDK2 revient à actionner les deux pédales à la fois.
3. **Note défavorable spécifique à la cible** : `15-PGDH` est un suppresseur de tumeur colique documenté (sa perte augmente fortement la tumorigenèse colique dans les modèles murins). Associer son inhibition à un châssis sélectionné pour sa cytotoxicité antitumorale rend l'évaluation de sécurité ininterprétable.
4. **Nuance honnête** : avec `5` contacts polaires dont `SER138_A` et `THR246_A`, c'est le candidat dont la pose prédite est la plus crédible mécanistiquement de tout le lot. Cela ne change pas le verdict — l'incompatibilité est pharmacologique, pas structurale — mais le **motif aminopyrazole-acétamide mérite d'être retenu comme point de départ de conception** d'un analogue dépourvu d'activité kinase.

- **Référence ChEMBL** : https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL114718
