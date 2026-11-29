# Audit IA — `CHEMBL3318275` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL3318275`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=S(=O)(Nc1cccc2ccccc12)c1ccc(C(F)(F)F)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.121 kcal/mol`** (conformations : `-10.171` / `-10.071` kcal/mol)
- Dispersion inter-conformations : `0.100 kcal/mol`
- Nouveaute : Tanimoto max `0.1818` · QED `0.7459`
- Contacts de poche : `14` dont `4` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, SER138_A, THR246_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `2.208 A` · interaction `-32.8 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 351.35` · `AlogP = 4.66` · `QED = 0.75` · `PSA = 46.17` · `HBA/HBD = 2/1` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL3318275` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Une annotation que je ne peux pas lever, et que je prefere signaler

Les `3` lignes d'activite sont :

- *Toxicite contre `Saccharomyces cerevisiae` 14328, evaluee comme **viabilite cellulaire** a `5 microM` apres `48 h`* : `Activity > 90 %`
- *Cytotoxicite contre cellules `HEK293T`, evaluee comme **viabilite cellulaire** a `5 microM` apres `48 h`* : `Activity > 90 %`
- *Inhibition de `ExoU` de `Pseudomonas aeruginosa` exprimee chez la levure* : `Activity = 45.4 %`, cible annotee **`Unchecked`**

Le probleme est le suivant : le champ `standard_type` dit *Toxicite* / *Cytotoxicite*, mais la description d'essai dit que la grandeur mesuree est la **viabilite**. Les deux lectures sont opposees.

- Si `> 90 %` designe la **viabilite conservee**, le compose est **non cytotoxique** a `5 microM` sur levure et sur cellules humaines — un excellent resultat.
- Si la valeur designe la **mortalite**, le compose est un **cytotoxique non specifique** actif a `5 microM` sur deux regnes, et il est a rejeter immediatement.

**La convention habituelle de `ChEMBL` pour une mesure « assessed as cell viability » est la viabilite conservee**, ce qui plaide pour la premiere lecture. Mais je n'ai pas de moyen de le verifier dans cette session, et l'ecart entre les deux conclusions est maximal. **Je signale l'ambiguite plutot que de choisir en silence.**

### 2. Ce que la troisieme ligne apporte

`45.4 %` d'inhibition de `ExoU`, une phospholipase `A2` effectrice de *Pseudomonas aeruginosa*, dans un criblage sur levure. Sous la premiere lecture, cela devient coherent : le compose inhibe `ExoU` **sans tuer** la levure ni les cellules humaines, ce qui est precisement le profil recherche dans ce type de criblage.

Cette coherence interne renforce la lecture favorable, sans la demontrer.

### 3. Un detail qui compte pour le projet

`ExoU` est une **phospholipase `A2`**. Les `PLA2` liberent l'acide arachidonique des phospholipides membranaires — c'est l'etape en amont de toute la cascade des prostaglandines, donc de la `PGE2` que la `15-PGDH` degrade.

Un compose qui touche une `PLA2`, meme bacterienne, merite un contre-dosage sur les `PLA2` humaines (`cPLA2`, `sPLA2`) avant d'etre interprete dans un programme `15-PGDH` : une inhibition de `PLA2` humaine **abaisserait** la `PGE2`, a rebours de l'objectif. *(Inference de famille enzymatique, explicite ; aucune mesure sur `PLA2` humaine n'existe pour ce compose.)*

### 4. Ce qu'il faut mesurer, dans l'ordre

1. **Lever l'ambiguite** : refaire une courbe de viabilite `HEK293T` a `5 microM`. C'est rapide et cela conditionne tout le reste.
2. **Dosage enzymatique `15-PGDH`**.
3. **Contre-dosage `cPLA2` et `sPLA2` humaines**, impose par l'activite `ExoU`.

### 5. Descripteurs

`cLogP = 4.66`, `TPSA = 46.17 A2`, `MW = 351.3`, `HBD = 1`, `3` liaisons rotatives, `QED = 0.7459`, amarrage `-10.121 kcal/mol`, `max Tanimoto = 0.1818`. Aucune alerte `PAINS` ni `Brenk`.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**. L'incertitude est ici **dans l'annotation elle-meme** : `Activity > 90 %` sur un essai decrit comme mesurant la viabilite peut signifier « non cytotoxique » ou « cytotoxique », et les deux conclusions sont opposees. La coherence avec l'inhibition d'`ExoU` plaide pour la lecture favorable. Un contre-dosage `PLA2` humaine s'impose par ailleurs.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*