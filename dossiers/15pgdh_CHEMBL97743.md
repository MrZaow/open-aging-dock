# Audit IA — `CHEMBL97743` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL97743`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(O)CCCCc1ccc(OCc2ccc3ccccc3n2)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.988 kcal/mol`** (conformations : `-9.957` / `-10.019` kcal/mol)
- Dispersion inter-conformations : `0.062 kcal/mol`
- Nouveaute : Tanimoto max `0.3438` · QED `0.6107`
- Contacts de poche : `16` dont `3` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD301_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 335.40` · `AlogP = 4.61` · `QED = 0.61` · `PSA = 59.42` · `HBA/HBD = 3/1` · `RotB = 8` · violations Ro5 : `0`

## 3. Bioactivites annotees — 2 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Cysteinyl leukotriene receptor | Homo sapiens | `Ki` | **`110 nM`** |
| Cavia porcellus | Cavia porcellus | `IC50` | **`450 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Cysteinyl leukotriene receptor a `110 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL97743` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : antagoniste du recepteur du leucotriene cysteinyle, confirme sur tissu isole.**

| Cible | Valeur |
|---|---|
| Recepteur du leucotriene D4 cysteinyle | `Ki = 110 nM` |
| Contractions induites par les leucotrienes, bandelette pulmonaire de cobaye | `IC50 = 450 nM` |

`110 nM` est au-dessus du seuil de `100 nM` — **de 10 %**. Le filtre conclut `propre`. C'est la cinquieme fois dans ces lots qu'une valeur se loge a moins de 10 % de la limite, apres `93 nM`, `98 nM`, `98 nM` et `104 nM`. **Qu'un seuil binaire tranche aussi souvent dans la marge d'erreur des essais est un resultat sur la regle, pas sur les molecules.**

**Ici le verdict ne depend pas du seuil, parce que l'activite est confirmee fonctionnellement.** L'inhibition des contractions induites par les leucotrienes sur bandelette pulmonaire a `450 nM` etablit un antagonisme effectif sur tissu vivant — ce qui est rare dans ce vivier et vaut davantage qu'une affinite de liaison. CysLT1 est la cible du montelukast : c'est un recepteur de mediateur lipidique parfaitement caracterise, et un antagonisme a cette puissance est une pharmacologie assumee, pas une trace.

**Cinquieme cible de la cascade des eicosanoides touchee dans ce vivier.** L'amarrage contre la poche de la 15-PGDH a desormais selectionne des ligands de la 5-lipoxygenase (quatre composes, `24` a `7200 nM`), de la LTA4 hydrolase (deux composes, `55` et `280 nM`, confirmes en sang total), des aldo-ceto-reductases AKR1B1/AKR1B10 (`98` et `20 nM`, l'AKR1B1 metabolisant elle-meme les prostaglandines), des recepteurs du leucotriene cysteinyle, et des quatre recepteurs de la PGE2.

**Cette convergence se lit dans les deux sens, et il faut dire les deux.** Elle suggere que la poche modelisee se comporte reellement comme un site de reconnaissance de mediateur lipidique, ce qui est un bon signe pour le modele. Elle signifie aussi que **tout essai in vivo d'inflammation ou de regeneration rendrait un resultat positif pour plusieurs de ces composes sans que la 15-PGDH y soit pour rien.** Je recommande d'ajouter 5-LOX, LTA4H, AKR1B1 et le panel des recepteurs prostanoides au contre-criblage obligatoire du programme.

**Le confondant est ici maximal.** Un antagoniste CysLT1 est anti-inflammatoire demontre sur le tissu pulmonaire et bronchique. Teste dans un modele inflammatoire ou regeneratif, ce candidat donnerait un signal positif **et ce signal serait entierement attribuable a la voie des leucotrienes**. Un candidat qui marche pour la mauvaise raison coute plus cher a un programme qu'un candidat qui echoue.

Structure : acide 5-[4-(quinolin-2-ylmethoxy)phenyl]pentanoique — acide carboxylique libre, chaine lipophile, heterocycle azote. C'est la topologie classique des antagonistes de leucotrienes, et c'est aussi, litteralement, un mime d'acide gras : ce qui explique a la fois son affinite pour un recepteur de mediateur lipidique et son bon score sur une poche a prostaglandine. `max_tanimoto = 0.3438`, la valeur la plus elevee du lot.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*