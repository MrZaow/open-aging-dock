# Dossier d'audit IA — `CHEMBL121967` sur `15-PGDH` (`HPGD`)

- **Identifiant interne** : `15pgdh_CHEMBL121967`
- **Cible** : `15-PGDH` (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
- **Molécule** : `CHEMBL121967` (ChEMBL 37 — coumarine–méthylène–*N*-benzylpipérazine)
- **SMILES** : `O=c1ccc2ccc(CN3CCN(Cc4ccccc4)CC3)cc2o1`
- **Verdict d'audit IA** : **`PROMISING_NOVEL`** *(le profil hors-cible le plus propre des 14 candidats audités — seule activité annotée à `2,7 µM`)*

---

## 1. Scores & contacts 3D

- **Affinité consensus** : `-10,765 kcal/mol` (seuil : `-9,74`)
  - `9PFL` : **`-11,417 kcal/mol`** | `9PFM` : `-10,113 kcal/mol`
  - *Écart inter-conformations* : **`1,304 kcal/mol`** — le plus élevé de tout le lot, **réserve principale**
- **Nouveauté** : Tanimoto max = `0,1940`
- **Profil physico-chimique** : `QED = 0,6871` (`MW = 334,42`, **`cLogP = 3,11`** — le plus bas des 14 candidats)
- **Contacts** : `14` résidus dont **`1`** polaire — `ALA140_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `LEU139_A`, `LEU191_A`, `MET143_A`, `NAD302_A`, `PHE185_A`, `PRO183_A`
- **Soumis par** : `MacBook-Air-de-Robin`

## 2. Bibliographie PubMed & ChEMBL

- **Lien `CHEMBL121967` ↔ `HPGD` sur PubMed** : **0 publication**.
- **Activités annotées** (`1` mesure / `1` cible) :

  | Cible | Organisme | Affinité |
  |---|---|---|
  | Récepteur dopaminergique D4 | *Homo sapiens* | `Ki = 2 700 nM` |

- **Lecture** : une seule mesure, micromolaire, sans pertinence pharmacologique aux expositions envisageables. **Aucune activité nanomolaire annotée sur aucune cible** — cas unique parmi les 14 candidats audités avec `CHEMBL113750`.

## 3. Justification (`PROMISING_NOVEL`)

1. **Échappe aux deux séries saturantes.** Le châssis coumarine-benzylpipérazine n'appartient ni à la série A (aryl-alcynyl-benzylpipéridine / NMDA) ni à la série B (aminopyrazole / CDK2) décrites dans la [note de méthode](_NOTE_METHODE_series_recurrentes.md). C'est une famille chimique distincte, ce qui a une valeur d'exploration en soi.
2. **Lipophilie la plus basse du lot (`cLogP = 3,11`).** C'est l'argument qui compte le plus ici : le score élevé n'est *pas* porté par la surface hydrophobe enfouie, contrairement aux candidats à `cLogP > 4,2`. La probabilité que le score reflète une complémentarité réelle est donc supérieure à la moyenne du lot.
3. **Contact avec `NAD302_A`**, cohérent pour une déshydrogénase NAD⁺-dépendante.

## 4. Réserves à lever

- **Dispersion inter-conformations de `1,304 kcal/mol`** : la pose est bien meilleure sur `9PFL` que sur `9PFM`. C'est le plus gros écart du lot et il interdit toute conclusion avant validation dynamique.
- **`1` seul contact polaire sur `14`** : l'azote basique de la pipérazine et le carbonyle de la coumarine offrent pourtant deux points d'ancrage potentiels vers `SER138_A` ou `THR246_A` — premier axe d'optimisation.
- **Coumarines et interférence de dosage** : la famille est connue pour sa fluorescence intrinsèque, qui peut perturber les tests enzymatiques en fluorescence. Prévoir un format de dosage orthogonal lors de la mesure `15-PGDH` réelle.

**Prochaines étapes recommandées, par ordre de priorité** :
1. **Validation MD GPU** : `tools/gpu_md_validate.py --target 15pgdh --mol-id CHEMBL121967 --ps 50` — à traiter en même temps que `CHEMBL113750`, les deux seuls candidats au profil hors-cible propre.
2. Si la pose tient à 310 K : mesure enzymatique `15-PGDH` en format non fluorescent.
3. Optimisation de l'ancrage polaire.

- **Référence ChEMBL** : https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL121967
