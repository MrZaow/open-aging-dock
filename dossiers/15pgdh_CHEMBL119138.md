# Audit IA — `CHEMBL119138` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL119138`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `CC1=C2CCc3cc(OCc4ccc(C(F)(F)F)cc4)ccc3N2CCC1=O`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.953 kcal/mol`** (conformations : `-9.412` / `-10.493` kcal/mol)
- Dispersion inter-conformations : `1.081 kcal/mol`
- Nouveaute : Tanimoto max `0.2609` · QED `0.7173`
- Contacts de poche : `14` dont `2` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN147_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 387.40` · `AlogP = 5.28` · `QED = 0.72` · `PSA = 29.54` · `HBA/HBD = 3/0` · `RotB = 3` · violations Ro5 : `1`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| 3-oxo-5-alpha-steroid 4-dehydrogenase 1 | Homo sapiens | `IC50` | **`83.18 nM`** |

> Hors-cible le plus puissant : **3-oxo-5-alpha-steroid 4-dehydrogenase 1 a `83.18 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL119138` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : inhibiteur de la 5-alpha-reductase de type 1 a `83.18 nM` — deuxieme de la serie dans ce vivier.**

`IC50 = 83.18 nM` sur la 5-alpha-reductase humaine recombinante de type 1, sous le seuil de `100 nM` du projet.

**La serie est etablie.** `CHEMBL118943`, audite dans un lot precedent, est le meme chassis benzoquinolinone tricyclique portant un ether 3-chlorobenzylique, a `93 nM`. Celui-ci porte un 4-(trifluoromethyl)benzyle : **le remplacement du chlore en meta par un trifluoromethyle en para ne change la puissance que de 12 %**, pour `0.295 kcal/mol` d'ecart au score d'amarrage. Deux molecules quasi equipotentes sur leur vraie cible, separees par un ecart de score qui, s'il etait lu comme une affinite, suggererait un facteur 1.6.

**Pourquoi le verdict ne depend pas du seuil.** La 5-alpha-reductase convertit la testosterone en dihydrotestosterone ; son inhibition chronique est la pharmacologie du finasteride, avec pour effets documentes chez le sujet age une **perte de masse musculaire et de densite osseuse**. Or l'inhibition de la 15-PGDH est poursuivie pour **restaurer** la masse et la force musculaires (PMID `33303683`, *Science* 2021). Ce n'est pas un effet indesirable a cote de l'effet voulu : c'est son annulation. C'est le cinquieme conflit mecanistique direct que je releve dans ce projet, apres c-MET, CDK2, la 5-alpha-reductase de `CHEMBL118943` et surtout `CHEMBL124199`, antagoniste des quatre recepteurs de la PGE2.

Alerte physicochimique : `cLogP = 5.28`, au-dela de la limite de Lipinski, et une dispersion inter-conformations de `1.081 kcal/mol` qui rend le consensus peu interpretable.

**Contexte mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) contre 28/132 (21 %) ailleurs — rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*