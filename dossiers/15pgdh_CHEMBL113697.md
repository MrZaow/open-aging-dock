# Dossier d'audit IA — `CHEMBL113697` sur `15-PGDH` (`HPGD`)

- **Identifiant interne** : `15pgdh_CHEMBL113697`
- **Cible** : `15-PGDH` (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
- **Molécule** : `CHEMBL113697` (ChEMBL 37 — benzoxazolone–butynyl–4-benzylpipéridine, **série A** de la [note de méthode](_NOTE_METHODE_series_recurrentes.md))
- **SMILES** : `Oc1nc2ccc(C#CCCN3CCC(Cc4ccccc4)CC3)cc2o1`
- **Verdict d'audit IA** : **`UNCERTAIN_NEEDS_DATA`** *(NMDA NR1 à `120 nM` — même niveau que `CHEMBL116224`, traité par cohérence comme une réserve et non un rejet)*

---

## 1. Scores & contacts 3D

- **Affinité consensus** : `-10,812 kcal/mol` (seuil : `-9,74`) — `9PFL` : `-10,589` | `9PFM` : `-11,034`
- **Nouveauté** : Tanimoto max = `0,1807` | `QED = 0,7076` (`MW = 360,46`, `cLogP = 4,23`)
- **Contacts** : `16` résidus dont **`1`** polaire — `ALA140_A`, `ASN95_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `LEU191_A`, `MET143_A`, `NAD301_A`
- **Soumis par** : `MacBook-Air-de-Robin`

## 2. Bibliographie PubMed & ChEMBL

- **Lien `CHEMBL113697` ↔ `HPGD` sur PubMed** : **0 publication**.
- **Activités annotées** (`3` mesures / `1` cible) :

  | Cible | Organisme | Affinité |
  |---|---|---|
  | NMDA NR1 (`GluN1`) | *Homo sapiens* | `IC50 = 120 nM` |

## 3. Justification (`UNCERTAIN_NEEDS_DATA`)

1. **Hors-cible à `120 nM`** — soit le même ordre de grandeur que `CHEMBL116224` (`110 nM`), classé `UNCERTAIN_NEEDS_DATA`. L'audit applique le même seuil de décision pour rester cohérent d'un dossier à l'autre : en dessous de `100 nM` → rejet, au-dessus → réserve documentée.
2. **Profil hors-cible mono-cible**, contrairement à `CHEMBL114644` : une seule activité annotée, ce qui laisse une marge d'optimisation par désaffinisation.
3. **Réserves** : `1` seul contact polaire sur `16`, et `cLogP = 4,23` dans la zone où le score Vina suit la lipophilie.

**Prochaine étape recommandée** : priorité basse. `CHEMBL113750` et `CHEMBL121967` offrent le même châssis avec un profil hors-cible nettement plus propre — les traiter d'abord.

- **Référence ChEMBL** : https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL113697
