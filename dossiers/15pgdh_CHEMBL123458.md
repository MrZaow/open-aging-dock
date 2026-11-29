# Audit IA — `CHEMBL123458` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL123458`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Oc1c(Cc2ccc(Cl)c(Cl)c2)ccc2ccccc12`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.123 kcal/mol`** (conformations : `-10.29` / `-9.957` kcal/mol)
- Dispersion inter-conformations : `0.333 kcal/mol`
- Nouveaute : Tanimoto max `0.2273` · QED `0.6678`
- Contacts de poche : `16` dont `2` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.703 A` · interaction `-34.94 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 303.19` · `AlogP = 5.44` · `QED = 0.67` · `PSA = 20.23` · `HBA/HBD = 1/1` · `RotB = 2` · violations Ro5 : `1`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Polyunsaturated fatty acid 5-lipoxygenase | Rattus norvegicus | `IC50` | **`180 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Polyunsaturated fatty acid 5-lipoxygenase a `180 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL123458` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Mesures

- **`5-lipoxygenase` : `IC50 = 180 nM`** (preparation cytosolique brute de cellules `RBL-1` de rat).
- **Modele in vivo** : `58 %` d'inhibition de l'oedeme auriculaire induit par l'acide arachidonique chez la souris, a `100 microg/oreille`.

`180 nM` est **au-dessus** du seuil de `100 nM` du projet — de peu. Le filtre ne se declenche pas.

### 2. Mais le probleme n'est pas le seuil, il est la voie

C'est le point important de ce dossier, et il vaut pour plusieurs candidats de ces files.

La `5-LOX` et la `15-PGDH` appartiennent **a la meme voie**, celle de l'acide arachidonique. La `5-LOX` consomme l'arachidonate pour produire les leucotrienes ; la `COX` le consomme pour produire la `PGE2` ; la `15-PGDH` degrade la `PGE2`.

Inhiber la `5-LOX` **detourne l'arachidonate vers la branche `COX`** et **eleve donc la `PGE2`** — c'est-a-dire produit, par une autre route, l'effet meme que l'inhibition de `15-PGDH` recherche.

La consequence est experimentale, pas theorique : **si ce compose est teste sur un modele a lecture `PGE2`, on ne pourra pas distinguer un effet `15-PGDH` d'un effet de detournement `5-LOX`.** Le resultat sera ininterpretable. S'y ajoute l'activite anti-inflammatoire in vivo deja demontree (`58 %` d'inhibition d'oedeme), qui confirme que l'effet sur la voie est reel chez l'animal.

### 3. Ce n'est pas isole dans cette file

`CHEMBL122780` est dans la meme file avec la **meme pharmacologie** : `5-LOX` a `3500 nM` et `52 %` d'inhibition du meme modele d'oedeme. Et dans la file precedente j'avais audite **cinq** inhibiteurs de `5-LOX` de la serie des 1-benzyl-2-naphtols.

**Au moins sept composes a activite `5-LOX` sont donc passes par ces files.** Un criblage d'amarrage sur `15-PGDH` enrichit en ligands d'autres enzymes du metabolisme de l'arachidonate — ce qui est mecaniquement attendu, puisqu'elles reconnaissent toutes des lipides a longue chaine carboxyles.

### 4. Pourquoi « incertain » et non « rejete »

L'activite hors-cible est **au-dessus du seuil**, l'effet sur la voie va dans le **meme sens** que l'objectif therapeutique, et il n'y a aucune toxicite documentee. Rejeter serait excessif. Mais le candidat ne peut pas servir de sonde : son profil rend toute lecture `PGE2` ambigue.

### 5. Ce qu'il faut mesurer

1. **Dosage enzymatique `15-PGDH`** avec mesure de puissance relative vis-a-vis de la `5-LOX`. Si le rapport n'est pas d'au moins deux ordres de grandeur en faveur de la cible, le candidat est inexploitable.
2. Dosage avec detergent : `cLogP 5.44`, `TPSA 20.23 A2`, `2` contacts polaires sur `16` — profil a risque d'agregation.

### 6. Descripteurs

`MW = 303.2`, `HBD = 1`, `QED = 0.6678`, amarrage `-10.123 kcal/mol`, `max Tanimoto = 0.2273`.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**. Inhibiteur de `5-LOX` a `180 nM`, au-dessus du seuil, actif in vivo. Le probleme n'est pas la valeur mais la voie : inhiber la `5-LOX` eleve la `PGE2` par detournement, donc rend toute lecture `PGE2` ininterpretable. Au moins sept composes `5-LOX` ont traverse ces files.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*