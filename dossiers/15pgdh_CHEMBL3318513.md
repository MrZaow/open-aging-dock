# Audit IA — `CHEMBL3318513` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL3318513`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `COc1ccc(CSC2=C(O)CC(c3ccccc3)CC2=O)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.041 kcal/mol`** (conformations : `-10.381` / `-9.702` kcal/mol)
- Dispersion inter-conformations : `0.679 kcal/mol`
- Nouveaute : Tanimoto max `0.2656` · QED `0.8454`
- Contacts de poche : `16` dont `3` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, PRO183_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 340.44` · `AlogP = 4.84` · `QED = 0.85` · `PSA = 46.53` · `HBA/HBD = 4/1` · `RotB = 5` · violations Ro5 : `0`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| L-lactate dehydrogenase A chain | Homo sapiens | `IC50` | **`100000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est L-lactate dehydrogenase A chain a `100000 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL3318513` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Une mesure, et c'est un vrai negatif sur une deshydrogenase a NAD+ — ce qui est plus informatif qu'il n'y parait.**

Unique entree ChEMBL : `IC50 = 100000 nM` sur la **lactate deshydrogenase A** humaine recombinante, mesuree par point final UV. C'est un resultat negatif net.

**Pourquoi ce negatif particulier compte pour ce projet.** La LDHA, comme la 15-PGDH, est une oxydoreductase **a NAD+** a repliement de Rossmann. J'ai relevé a plusieurs reprises dans ce vivier une convergence vers les sites a dinucleotide — aldo-ceto-reductases a NADPH (`20` et `98 nM`), tankyrases a NAD+, amine oxydases a FAD, ACMSD dans la biosynthese du NAD+. **Cette molecule-ci a ete explicitement testee sur une telle enzyme et n'y touche pas a 100 uM.** C'est un argument de selectivite, pas une lacune — et le contre-criblage du projet, qui rend `propre` aussi bien pour une molecule testee et negative que pour une molecule jamais testee, ne le capte pas.

**Descripteurs favorables.** `QED = 0.845`, le meilleur du lot ; **3 contacts polaires sur 16**, au-dessus de la mediane du vivier ; aucune alerte PAINS. `max_tanimoto = 0.2656`.

**Mais une alerte structurale serieuse, que le profilage ne declenche pas.** La molecule est un **2-(benzylthio)cyclohex-2-ene-1,3-dione** : un 1,3-dicetone enolisable portant un thioether en position 2. Ce motif pose deux problemes distincts. D'abord, les 1,3-dicetones enolisables sont des **chelateurs bidentes de metaux** et apparaissent frequemment comme touches non specifiques dans les essais sur metalloenzymes. Ensuite, le vinyl-thioether conjugue a deux carbonyles est un site d'echange de thiol : le benzylthiolate est un bon groupe partant, donc la molecule peut echanger avec le glutathion ou avec une cysteine de surface.

Deux autres molecules du vivier partagent ce chassis dione (`CHEMBL3318511`, `CHEMBL3318537`), ce qui en fait une sous-serie et non un cas isole.

**Donnees requises : stabilite en presence de glutathion (5 mM, 24 h), dosage 15-PGDH avec et sans detergent non ionique, et controle de chelation (ajout d'EDTA).** Si la molecule survit a ces trois controles, ses descripteurs justifieraient un dosage direct.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*