# Audit IA — `CHEMBL122991` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL122991`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Oc1c(Cc2cccc(C(F)(F)F)c2)ccc2ccccc12`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.717 kcal/mol`** (conformations : `-10.827` / `-10.607` kcal/mol)
- Dispersion inter-conformations : `0.220 kcal/mol`
- Nouveaute : Tanimoto max `0.2174` · QED `0.6934`
- Contacts de poche : `14` dont `3` polaire(s)
- Residus contactes : `GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, PRO183_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.465 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 302.30` · `AlogP = 5.16` · `QED = 0.69` · `PSA = 20.23` · `HBA/HBD = 1/1` · `RotB = 2` · violations Ro5 : `1`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Polyunsaturated fatty acid 5-lipoxygenase | Rattus norvegicus | `IC50` | **`270 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Polyunsaturated fatty acid 5-lipoxygenase a `270 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL122991` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Activite 5-lipoxygenase mesuree

ChEMBL, interroge cette session : **`Polyunsaturated fatty acid 5-lipoxygenase`, `IC50 = 270 nM`** (Rattus norvegicus).

`270 nM` est au-dessus de la barre des `100 nM` du projet. Le filtre automatique ne se declenche donc pas — mais le motif de rejet qui suit ne depend pas du seuil, il depend de la voie touchee.

### 2. Le hors-cible converge avec la cible sur la PGE2

`15-PGDH` degrade la `PGE2` : l'inhiber en eleve le niveau tissulaire, et c'est le mecanisme therapeutique vise.

La `5-lipoxygenase` consomme l'acide arachidonique pour produire les leucotrienes. L'inhiber **detourne le flux d'arachidonate vers la voie COX**, ce qui eleve egalement la `PGE2`.

Les deux activites poussent donc la `PGE2` dans **le meme sens, par deux voies independantes**. Un resultat positif en regeneration musculaire serait **structurellement ininterpretable** : rien ne permettrait de l'attribuer a `15-PGDH` plutot qu'au detournement du flux eicosanoide. Le facteur de confusion porte exactement sur la variable mesuree, ce qui le rend disqualifiant quelle que soit la puissance exacte.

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


### 3. Descripteurs et pose

`cLogP = 5.16` — au-dessus de la limite de Lipinski — `TPSA = 20.23 A2`, `MW = 302.3`, un seul donneur de liaison hydrogene. Pose : `-10.717 kcal/mol`, `14` contacts dont `3` polaires, dynamique `STABLE_BINDER` a `RMSD 1.465 A`.

Avec `TPSA 20.23` pour un score de `-10.717 kcal/mol`, ce candidat illustre le biais anti-polaire que j'ai mesure sur l'ensemble de la file : le score est porte par l'enfouissement de surface apolaire, pas par la reconnaissance.

Le naphtol libre merite une mention : les phenols etendus sont redox-actifs et constituent une source classique d'interference dans les dosages enzymatiques.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Activite `5-lipoxygenase` a `270 nM`, sur une voie eicosanoide qui converge avec la cible : toute elevation de `PGE2` observee serait ininterpretable. Membre d'une serie de cinq 1-benzyl-2-naphtols que le filtre de nouveaute compte comme cinq decouvertes independantes.
---

*Note de methode : ce dossier distingue ce qui est mesure (valeurs ChEMBL et PubMed interrogees en direct, descripteurs et sous-structures RDKit calcules) de ce qui est infere. Les inferences sont signalees comme telles.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*