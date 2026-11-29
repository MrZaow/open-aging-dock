# Audit IA — `CHEMBL122009` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL122009`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `COc1ccc(CCCC(=O)O)cc1C(=O)NCc1ccc(C(F)(F)F)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.095 kcal/mol`** (conformations : `-10.082` / `-10.108` kcal/mol)
- Dispersion inter-conformations : `0.026 kcal/mol`
- Nouveaute : Tanimoto max `0.2` · QED `0.7071`
- Contacts de poche : `17` dont `8` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET213_A, NAD301_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.186 A` · interaction `-33.07 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 395.38` · `AlogP = 4.05` · `QED = 0.71` · `PSA = 75.63` · `HBA/HBD = 3/2` · `RotB = 8` · violations Ro5 : `0`

## 3. Bioactivites annotees — 5 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Peroxisome proliferator-activated receptor alpha | Homo sapiens | `EC50` | **`2200 nM`** |
| Peroxisome proliferator-activated receptor gamma | Homo sapiens | `EC50` | **`3000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Peroxisome proliferator-activated receptor alpha a `2200 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL122009` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Mesures

| Isoforme | Essai | `EC50` |
|---|---|---|
| `PPAR-alpha` | transactivation, chimere `Gal4`, `CHO-K1` | **`2200 nM`** |
| `PPAR-gamma` | transactivation, chimere `Gal4`, `CHO-K1` | **`3000 nM`** |
| `PPAR-delta` | chimere `Gal4`, `CHO-K1` | `Not Active` |

C'est un **agoniste dual `PPAR-alpha`/`gamma`**, de la famille des glitazars, a l'echelle micromolaire. Les deux valeurs sont `30` fois **au-dessus** du seuil de `100 nM`.

### 2. Pourquoi je ne rejette pas, alors que j'ai rejete trois composes `PPAR-gamma`

C'est la question que ce dossier doit trancher honnetement.

J'ai rejete dans ces files l'`efatutazone` (`PPAR-gamma` a `0,038 nM`) et l'`englitazone` (glitazone de phase 2, activite in vivo demontree), au motif que l'adipogenese induite par l'activation `PPAR-gamma` s'oppose a la regeneration musculaire visee.

Ici l'activation `PPAR-gamma` est mesuree a **`3000 nM`**, soit environ **`78,947` fois** plus faible que celle de l'efatutazone. Appliquer le meme verdict a des puissances separees par cinq ordres de grandeur serait incoherent, et viderait le seuil de `100 nM` de son sens.

**Mais un agoniste `PPAR-gamma` faible reste un agoniste `PPAR-gamma`.** La transactivation est mesuree, pas inferee. Et l'activation `PPAR-alpha` concomitante a `2200 nM` ajoute une modulation du metabolisme lipidique hepatique. Pour un traitement chronique, ces effets s'accumulent meme a faible puissance.

Le verdict correct est donc l'incertitude assortie d'une exigence precise, pas le rejet.

### 3. Le contraste avec `CHEMBL120045` est instructif

Un autre candidat de cette meme file, `CHEMBL120045`, a ete soumis **au meme essai** et s'est revele **inactif sur les trois isoformes**. Les deux composes sont donc directement comparables, et le pipeline les traite identiquement — il classe les deux « propres », puisque ni `2200` ni `3000 nM` ne franchissent le seuil, et que `Not Active` n'est pas une valeur.

**Un criblage qui ne sait pas distinguer un agoniste `PPAR-gamma` micromolaire d'un compose teste et negatif perd l'information la plus utile du lot.**

### 4. Ce qu'il faut mesurer, dans l'ordre

1. **Dosage enzymatique `15-PGDH`** et calcul du rapport contre `PPAR-gamma`. Deux ordres de grandeur minimum.
2. Si le rapport est insuffisant, preferer `CHEMBL120045`, qui porte le meme type de chassis acide sans l'activite `PPAR`.
3. Essai d'adipogenese sur `3T3-L1`, pour verifier que la faible transactivation ne se traduit pas en differenciation adipocytaire.

### 5. Descripteurs

`cLogP = 4.05`, `TPSA = 75.63 A2`, `MW = 395.4`, `HBD = 2`, `8` liaisons rotatives — le plus flexible de la file. `8` contacts polaires sur `17`. Amarrage `-10.095 kcal/mol`, `max Tanimoto = 0.2`.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**. Agoniste dual `PPAR-alpha`/`gamma` a `2200` et `3000 nM`, soit `30` fois au-dessus du seuil. Quatrieme compose `PPAR` de ces files, mais cinq ordres de grandeur moins puissant que l'efatutazone que j'ai rejetee : le rejet serait incoherent. Le rapport de selectivite contre la cible doit etre mesure.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*