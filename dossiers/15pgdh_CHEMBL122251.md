# Audit IA — `CHEMBL122251` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL122251`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(c1ccccc1)c1ccc2ccccc2c1O`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.475 kcal/mol`** (conformations : `-10.646` / `-10.304` kcal/mol)
- Dispersion inter-conformations : `0.342 kcal/mol`
- Nouveaute : Tanimoto max `0.1754` · QED `0.7007`
- Contacts de poche : `13` dont `3` polaire(s)
- Residus contactes : `GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, PRO183_A, SER138_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `2.265 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 248.28` · `AlogP = 3.78` · `QED = 0.70` · `PSA = 37.30` · `HBA/HBD = 2/1` · `RotB = 2` · violations Ro5 : `0`

## 3. Bioactivites annotees — 4 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Polyunsaturated fatty acid 5-lipoxygenase | Rattus norvegicus | `IC50` | **`20000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Polyunsaturated fatty acid 5-lipoxygenase a `20000 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL122251` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Le seul membre inactif de la serie — et c'est ce qui le rend utile

ChEMBL, interroge cette session : **`Polyunsaturated fatty acid 5-lipoxygenase`, `IC50 = 20000 nM`**, soit **`20 microM`**.

A cette concentration, le compose est **inactif** sur la `5-lipoxygenase`. Contrairement aux quatre autres membres de son chassis presents dans cette file, il ne porte donc **aucune activite hors-cible disqualifiante**, et le facteur de confusion eicosanoide qui me fait rejeter les autres ne s'applique pas ici avec la meme force.

Je ne le rejette pas.

### La serie complete, et ce qu'elle revele sur le score

**Cinq 1-benzyl-2-naphtols du meme chassis** figurent simultanement dans cette file, tous avec une activite `5-lipoxygenase` mesuree dans ChEMBL (relevee cette session) :

| Molecule | Amarrage | 5-LOX | cLogP |
|---|---|---|---|
| `CHEMBL123283` | `-11.095 kcal/mol` | `62 nM` | `4.75` |
| `CHEMBL122991` | `-10.717 kcal/mol` | `270 nM` | `5.16` |
| `CHEMBL123135` | `-10.494 kcal/mol` | `52 nM` | `4.79` |
| `CHEMBL123080` | `-10.482 kcal/mol` | `130 nM` | `4.28` |
| `CHEMBL122251` | `-10.475 kcal/mol` | `20000 nM` | `3.78` |

Deux mesures faites sur ce tableau :

1. **L'etendue des scores d'amarrage sur toute la serie est de `0.620 kcal/mol`**, alors que la puissance de ces memes molecules sur leur vraie cible varie d'un **facteur 385**. A l'interieur d'un chassis congenerique, la fonction de score ne discrimine donc pas — et les ecarts qui separent les candidats en haut de cette file sont du meme ordre que cette etendue.
2. **Le filtre de nouveaute compte la serie cinq fois.** Les cinq ont un `max Tanimoto` de `0.17` a `0.22` contre les actifs `15-PGDH` connus, donc toutes « nouvelles », alors qu'elles sont une seule famille chimique. Un regroupement par squelette de Murcko avant soumission les replierait en une entree.


### 2. Ce candidat est le controle de structure-activite de sa propre serie

C'est la l'interet reel de ce dossier. Ce compose differe des autres membres par une modification unique et nette : **le pont methylene `-CH2-` est remplace par un carbonyle `-C(=O)-`** (le `SMILES` est `O=C(c1ccccc1)c1ccc2ccccc2c1O`, une 2-benzoyl-naphtalenol contre des 1-benzyl-2-naphtols).

Cette seule modification fait perdre **un facteur 385** d'activite sur la `5-LOX` par rapport au meilleur de la serie. L'information est exploitable : si l'activite `15-PGDH` de cette serie devait etre mesuree, **ce compose est le controle negatif apparie dont on dispose deja**. Le tester en meme temps que `CHEMBL123135` repond en une experience a la question « l'effet observe vient-il de la `5-LOX` ou de `15-PGDH` ? ».

Et le point qui compte pour le pipeline : **son score d'amarrage est a `0.620 kcal/mol` du meilleur de la serie**, alors qu'il est 385 fois moins actif sur la cible reelle du chassis. La fonction de score ne distingue pas l'actif de l'inactif a l'interieur du chassis.

### 3. Reserves qui empechent de promouvoir

- **Le motif 2-hydroxyaryl-cetone** est un chelateur de metaux bidentate reconnu et une source frequente d'interference dans les dosages enzymatiques. A verifier au moment du dosage, avec un controle de dependance au temps et a la preincubation. *(Alerte de chimie, non declenchee par les catalogues `PAINS` ou `Brenk` de RDKit, que j'ai passes ici : les deux sont negatifs.)*
- **Le dossier est mince** : `4` mesures au total, `0` publication PubMed. L'absence de hors-cible annote reflete l'absence de criblage.
- **Le phenol etendu** est redox-actif.

### 4. Ce qu'il faudrait mesurer

1. **Dosage enzymatique `15-PGDH`**, en parallele avec `CHEMBL123135` (le membre actif sur `5-LOX`) : la comparaison appariee est l'experience la plus informative que cette serie permette.
2. **Controle d'interference** : dependance au temps, preincubation, et un test en presence de detergent.
3. Panel de selectivite, le dossier ChEMBL etant quasi vide.

### 5. Descripteurs et pose

`cLogP = 3.78` — le plus bas de la serie — `TPSA = 37.3 A2`, `MW = 248.3`, le plus petit compose de la file. Pose : `-10.475 kcal/mol`, `13` contacts dont `3` polaires, dynamique `STABLE_BINDER` a `RMSD 2.265 A` — l'un des `RMSD` les plus eleves de la file, donc une pose qui se deforme notablement a 310 K.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**. Seul membre de sa serie sans activite `5-LOX` exploitable (`20 microM`), donc sans le facteur de confusion eicosanoide qui disqualifie les quatre autres. Mais dossier quasi vide, pose instable, et un motif 2-hydroxyaryl-cetone chelateur a controler. Sa vraie valeur est d'etre **le controle negatif apparie** de sa propre serie.
---

*Note de methode : ce dossier distingue ce qui est mesure (valeurs ChEMBL et PubMed interrogees en direct, descripteurs et sous-structures RDKit calcules) de ce qui est infere. Les inferences sont signalees comme telles.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*