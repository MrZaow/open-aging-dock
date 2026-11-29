# Audit IA — `CHEMBL122780` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL122780`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `COc1ccc2ccc(Cc3ccccc3)c(O)c2c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.193 kcal/mol`** (conformations : `-10.335` / `-10.05` kcal/mol)
- Dispersion inter-conformations : `0.285 kcal/mol`
- Nouveaute : Tanimoto max `0.2308` · QED `0.7699`
- Contacts de poche : `14` dont `2` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, PRO183_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.626 A` · interaction `-26.69 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 264.32` · `AlogP = 4.14` · `QED = 0.77` · `PSA = 29.46` · `HBA/HBD = 2/1` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Polyunsaturated fatty acid 5-lipoxygenase | Rattus norvegicus | `IC50` | **`3500 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Polyunsaturated fatty acid 5-lipoxygenase a `3500 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL122780` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Mesures

- `5-lipoxygenase` : **`IC50 = 3500 nM`** (`3.5 microM`), cellules `RBL-1` de rat.
- `52 %` d'inhibition de l'oedeme auriculaire a l'acide arachidonique chez la souris, a `100 microg/oreille`.

`3.5 microM` : `35` fois **au-dessus** du seuil du projet. L'activite hors-cible est faible.

### 2. Le meme couple que `CHEMBL123458`, un cran plus bas

Ces deux candidats partagent la meme pharmacologie et les memes deux essais :

| Candidat | `5-LOX` | Oedeme auriculaire | Amarrage |
|---|---|---|---|
| `CHEMBL123458` | `180 nM` | `58 %` | `-10.123 kcal/mol` |
| `CHEMBL122780` (ce candidat) | `3500 nM` | `52 %` | `-10.193 kcal/mol` |

Un facteur **`19`** sur l'activite `5-LOX`, pour un ecart d'amarrage de **`0.070 kcal/mol`**. C'est la troisieme paire de cette file sur laquelle je constate que le score ne suit pas la pharmacologie.

Et pourtant, l'inhibition in vivo de l'oedeme reste comparable (`52 %` contre `58 %`) alors que la puissance enzymatique differe d'un facteur `19`. **Cela suggere que l'effet in vivo de ces deux composes ne passe pas uniquement par la `5-LOX`** — un point qui merite d'etre signale a quiconque voudrait utiliser ce modele d'oedeme comme lecture.

### 3. Lecture pour le projet

Meme raisonnement de voie que pour `CHEMBL123458` : la `5-LOX` et la `15-PGDH` sont sur la voie de l'acide arachidonique, et inhiber la `5-LOX` eleve la `PGE2` par detournement vers la branche `COX`. Ici l'activite est assez faible (`3.5 microM`) pour que la confusion soit moins probable, mais elle existe.

### 4. Le candidat lui-meme

Molecule petite : `MW 264.3`, `3` liaisons rotatives, `cLogP 4.14`, `TPSA 29.46 A2`. Aucune alerte `PAINS` ni `Brenk`. L'activite sur `15-PGDH` n'a jamais ete mesuree.

Reserve : `2` contacts polaires sur `14` — la pose repose largement sur de l'enfouissement apolaire, ce qui demande une confirmation experimentale avec detergent.

### 5. Ce qu'il faut mesurer

1. **Dosage enzymatique `15-PGDH`**, avec et sans detergent.
2. Mesure de selectivite `15-PGDH` contre `5-LOX` : un rapport d'au moins deux ordres de grandeur est necessaire pour que le compose soit exploitable comme sonde.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**. Inhibiteur faible de `5-LOX` (`3.5 microM`, soit `35` fois au-dessus du seuil), mais actif in vivo a un niveau comparable a un congenere `19` fois plus puissant — ce qui suggere un effet in vivo non exclusivement `5-LOX`.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*