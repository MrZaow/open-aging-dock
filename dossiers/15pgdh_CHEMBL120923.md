# Audit IA — `CHEMBL120923` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL120923`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `CC1=C2CCc3cc(C(=O)Oc4ccc(C)cc4)ccc3N2CCC1=O`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.595 kcal/mol`** (conformations : `-10.685` / `-10.504` kcal/mol)
- Dispersion inter-conformations : `0.181 kcal/mol`
- Nouveaute : Tanimoto max `0.2394` · QED `0.6029`
- Contacts de poche : `16` dont `2` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `2.278 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 347.41` · `AlogP = 4.21` · `QED = 0.60` · `PSA = 46.61` · `HBA/HBD = 4/0` · `RotB = 2` · violations Ro5 : `0`

## 3. Bioactivites annotees — 5 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| 3-oxo-5-alpha-steroid 4-dehydrogenase 1 | Homo sapiens | `IC50` | **`102 nM`** |
| 3-oxo-5-alpha-steroid 4-dehydrogenase 2 | Homo sapiens | `IC50` | **`553 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est 3-oxo-5-alpha-steroid 4-dehydrogenase 1 a `102 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL120923` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Un inhibiteur de la 5-alpha-reductase

ChEMBL, interroge cette session : **`3-oxo-5-alpha-steroid 4-dehydrogenase 1`, `IC50 = 102 nM`** (Homo sapiens), et `3-oxo-5-alpha-steroid 4-dehydrogenase 2` a `553 nM`.

Il faut etre exact sur le seuil : `102 nM` est **au-dessus** de la barre des `100 nM` du projet, de tres peu. La regle automatique `FAIL_KNOWN_OFFTARGET` ne se declenche donc pas.

**Et c'est precisement ce qui rend ce cas interessant : le filtre generique le laisse passer, et le mecanisme le disqualifie completement.**

### 2. Le mecanisme annule l'objectif therapeutique

La 5-alpha-reductase convertit la testosterone en **dihydrotestosterone (DHT)**, l'androgene le plus puissant. L'inhiber abaisse la `DHT` tissulaire — c'est le mecanisme du finasteride et du dutasteride.

Or la signalisation androgenique est **l'un des principaux leviers anabolisants du muscle squelettique**. La perte de masse et de force musculaires liee a l'age est partiellement attribuee au declin androgenique, et c'est un axe therapeutique reconnu de la sarcopenie.

Administrer un inhibiteur de la 5-alpha-reductase pour **restaurer la masse musculaire chez le sujet age** revient donc a reduire pharmacologiquement le signal anabolisant que l'on cherche a soutenir. Les deux effets ne s'additionnent pas : ils se soustraient.

S'y ajoute, dans cette population, le profil d'effets indesirables documente de la classe : troubles sexuels, effets sur l'humeur, et une persistance rapportee des symptomes apres arret.

**C'est le cinquieme compose de cette file dont la pharmacologie etablie travaille contre l'objectif du projet** — apres le `pexidartinib`, l'`efatutazone`, l'`EVP4593` et l'inhibiteur de `CDK2` audite dans la meme vague. Cette recurrence est le resultat le plus solide de mes trois tours d'audit : **le criblage ne filtre pas sur le sens de l'effet biologique**, seulement sur la puissance hors-cible.

### 3. Une reserve chimique de plus : la liaison ester

Le `SMILES` est `CC1=C2CCc3cc(C(=O)Oc4ccc(C)cc4)ccc3N2CCC1=O`. Le groupe reliant les deux parties de la molecule est un **ester d'aryle**.

Les esters d'aryle sont hydrolyses rapidement par les carboxylesterases plasmatiques et hepatiques. En pratique, l'espece a laquelle l'organisme serait expose n'est probablement pas celle qui a ete amarree, mais ses deux fragments d'hydrolyse. *(Inference de chimie, non mesuree ici : je constate la fonction ester et le fait documente que cette classe est labile. Un dosage de stabilite plasmatique trancherait en une journee.)*

C'est le meme type de probleme que celui souleve pour la serie `CHEMBL33185xx` de cette file, ou l'amarrage porte sur une forme neutre alors que l'espece a `pH 7,4` est anionique : **le pipeline amarre la structure telle qu'elle est ecrite, sans verifier que cette structure est celle qui existe dans le milieu.**

### 4. Descripteurs et pose

`cLogP = 4.21`, `TPSA = 46.61 A2`, `MW = 347.4`. Pose : `-10.595 kcal/mol`, `16` contacts dont `2` polaires, dynamique `STABLE_BINDER` a `RMSD 2.278 A` — l'un des `RMSD` les plus eleves de la file, donc une pose qui se deforme notablement a 310 K.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Inhibiteur de la 5-alpha-reductase de type 1 a `102 nM`. Le seuil generique de `100 nM` ne l'attrape pas, mais le mecanisme est disqualifiant : abaisser la `DHT` reduit le signal anabolisant androgenique du muscle, soit l'inverse de l'effet recherche. Reserve supplementaire sur la labilite de la liaison ester.
---

*Note de methode : ce dossier distingue ce qui est mesure (valeurs ChEMBL et PubMed interrogees en direct, descripteurs et sous-structures RDKit calcules) de ce qui est infere. Les inferences sont signalees comme telles.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*