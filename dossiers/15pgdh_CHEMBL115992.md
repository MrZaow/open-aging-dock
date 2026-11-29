# Dossier d'audit IA — `CHEMBL115992` sur `15-PGDH` (`HPGD`)

- **Identifiant interne** : `15pgdh_CHEMBL115992`
- **Cible** : `15-PGDH` (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
- **Molécule** : `CHEMBL115992` (ChEMBL 37 — anilide cyclohexylpropanoïque *N*-pipéronylée)
- **SMILES** : `Cc1ccc(NC(=O)CCC2CCCCC2)cc1NCc1ccc2c(c1)OCO2`
- **Verdict d'audit IA** : **`UNCERTAIN_NEEDS_DATA`** *(hors-cible modéré — modulateur du récepteur LDL à `600 nM` — mais lipophilie hors bornes : `cLogP = 5,63`)*

---

## 1. Scores & contacts 3D

- **Affinité consensus** : `-10,792 kcal/mol` (seuil : `-9,74`) — `9PFL` : `-11,087` | `9PFM` : `-10,497`
- **Nouveauté** : Tanimoto max = `0,2683` | **`QED = 0,6384`** (le plus faible du lot, `MW = 394,52`, **`cLogP = 5,63`**)
- **Contacts** : `18` résidus dont **`3`** polaires — `ALA140_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `LEU191_A`, `MET143_A`, `MET213_A`, `NAD302_A`
- **Soumis par** : `MacBook-Air-de-Robin`

## 2. Bibliographie PubMed & ChEMBL

- **Lien `CHEMBL115992` ↔ `HPGD` sur PubMed** : **0 publication**.
- **Activités annotées** (`2` mesures / `2` cibles) :

  | Cible | Système | Affinité |
  |---|---|---|
  | **Récepteur LDL** (`LDLR`) | *Homo sapiens* | `EC50 = 600 nM` |
  | HepG2 (hépatocytes) | cellulaire | mesure sans valeur exploitable |

## 3. Justification (`UNCERTAIN_NEEDS_DATA`)

1. **Hors-cible ni disqualifiant ni rassurant.** Un activateur du récepteur LDL à `600 nM` n'a rien d'un signal de toxicité — l'augmentation de l'expression du LDLR est même un mécanisme hypocholestérolémiant recherché. Ce composé échappe donc au motif de rejet qui frappe les séries A et B.
2. **Mais la lipophilie disqualifie l'interprétation du score.** À `cLogP = 5,63`, le composé sort des bornes usuelles de *drug-likeness* et entre dans le régime où le score Vina suit mécaniquement la surface hydrophobe enfouie. Le précédent `15pgdh_BROAD_04077` relevait la même anomalie (`cLogP = 5,54`), et `CHEMBL120066` (`cLogP = 5,59`) a effectivement dérivé en dynamique moléculaire (`MARGINAL_BINDER`, `3,158 Å`).
3. **`QED = 0,6384`** : le profil *drug-like* le plus dégradé des 14 candidats audités.

**Prochaine étape recommandée** : ne pas investir de temps GPU avant les candidats propres (`CHEMBL113750`, `CHEMBL121967`, `CHEMBL114667`). Si une validation MD est lancée malgré tout, la probabilité de dérive est élevée au vu du précédent `CHEMBL120066`.

- **Référence ChEMBL** : https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL115992
