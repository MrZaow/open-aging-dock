# Audit IA — `CHEMBL123080` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL123080`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Oc1c(Cc2ccc(F)cc2)ccc2ccccc12`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.482 kcal/mol`** (conformations : `-10.691` / `-10.274` kcal/mol)
- Dispersion inter-conformations : `0.417 kcal/mol`
- Nouveaute : Tanimoto max `0.1692` · QED `0.7215`
- Contacts de poche : `14` dont `2` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, PRO183_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.114 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 252.29` · `AlogP = 4.28` · `QED = 0.72` · `PSA = 20.23` · `HBA/HBD = 1/1` · `RotB = 2` · violations Ro5 : `0`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Polyunsaturated fatty acid 5-lipoxygenase | Rattus norvegicus | `IC50` | **`130 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Polyunsaturated fatty acid 5-lipoxygenase a `130 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL123080` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Activite 5-lipoxygenase mesuree

ChEMBL, interroge cette session : **`Polyunsaturated fatty acid 5-lipoxygenase`, `IC50 = 130 nM`** (Rattus norvegicus).

`130 nM` est **au-dessus** de la barre des `100 nM` du projet, de peu. Le filtre automatique ne se declenche donc pas — mais le motif de rejet qui suit ne depend pas du seuil, il depend de la voie metabolique touchee.

### 2. Le hors-cible est sur la meme voie que la cible — c'est la le probleme

`15-PGDH` degrade la `PGE2` : l'inhiber fait monter la `PGE2` tissulaire, et c'est tout le mecanisme therapeutique vise par le projet.

La `5-lipoxygenase` consomme l'acide arachidonique pour produire les leucotrienes. L'inhiber **detourne le flux d'arachidonate vers la voie COX**, ce qui fait egalement monter la `PGE2`.

Les deux activites de cette molecule poussent donc la `PGE2` dans **le meme sens, par deux voies independantes**. Dans une experience de regeneration musculaire, un resultat positif serait **structurellement ininterpretable** : rien ne permettrait d'attribuer l'effet a l'inhibition de `15-PGDH` plutot qu'au detournement du flux eicosanoide.

Ce n'est pas un effet indesirable peripherique que l'on pourrait accepter : c'est un facteur de confusion place exactement sur la variable mesuree. Et il est disqualifiant quelle que soit la puissance exacte, ce qui est la raison pour laquelle je rejette aussi les membres de la serie situes au-dessus du seuil de `100 nM`.

### La serie entiere est dans la file, et elle revele une limite du score

Ce candidat n'est pas isole. **Cinq 1-benzyl-2-naphtols du meme chassis** figurent simultanement dans la file d'audit, tous avec une activite `5-lipoxygenase` mesuree dans ChEMBL (valeurs relevees cette session) :

| Molecule | Amarrage | 5-LOX | cLogP |
|---|---|---|---|
| `CHEMBL123283` | `-11.095 kcal/mol` | `62 nM` | `4.75` |
| `CHEMBL122991` | `-10.717 kcal/mol` | `270 nM` | `5.16` |
| `CHEMBL123135` | `-10.494 kcal/mol` | `52 nM` | `4.79` |
| `CHEMBL123080` | `-10.482 kcal/mol` | `130 nM` | `4.28` |
| `CHEMBL122251` | `-10.475 kcal/mol` | `20000 nM` | `3.78` |

Deux mesures faites sur ce tableau, et elles portent au-dela de ce candidat :

1. **L'etendue des scores d'amarrage sur toute la serie est de `0.620 kcal/mol`**, alors que la puissance de ces memes molecules sur leur vraie cible varie d'un **facteur 385** (`52` a `20000 nM`). Le dernier du tableau, `CHEMBL122251`, est pratiquement inactif sur la `5-LOX` (`20000 nM`) et recoit pourtant un score a `0.620 kcal/mol` du meilleur de la serie.

   Autrement dit : **a l'interieur d'un chassis congenerique, la fonction de score ne discrimine pas.** Les ecarts qui separent les candidats en haut de cette file sont du meme ordre de grandeur que cette etendue — ils ne sont donc pas interpretables comme des differences d'affinite.

2. **Le filtre de nouveaute laisse passer la serie en bloc.** Les cinq molecules ont un `max Tanimoto` contre les actifs `15-PGDH` connus compris entre `0.1692` et `0.2174`, donc toutes « nouvelles ». Mais entre elles, leur similarite de Morgan va de `0.23` a `0.64` : c'est **une seule famille chimique comptee cinq fois**. Le filtre mesure la distance a la cible, jamais la redondance interne de la file.

   Un regroupement par squelette de Murcko avant soumission replierait ces cinq entrees en une seule.


### 4. Descripteurs et pose

`cLogP = 4.28`, `TPSA = 20.23 A2`, `MW = 252.3`. Pose : `-10.482 kcal/mol`, `14` contacts dont `2` polaires, dynamique `STABLE_BINDER` a `RMSD 1.114 A`.

Le naphtol libre merite une mention : les phenols etendus sont redox-actifs et constituent une source classique d'interference dans les dosages enzymatiques. A verifier au moment du dosage, pas avant.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Activite `5-lipoxygenase` a `130 nM`, sur une voie eicosanoide qui converge avec la cible : toute elevation de `PGE2` observee serait ininterpretable. Le compose appartient en outre a une serie de cinq 1-benzyl-2-naphtols presents simultanement dans la file, que le filtre de nouveaute compte comme cinq decouvertes independantes.
---

*Note de methode : ce dossier distingue ce qui est mesure (valeurs ChEMBL et PubMed interrogees en direct, descripteurs et sous-structures RDKit calcules) de ce qui est infere. Les inferences sont signalees comme telles.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*