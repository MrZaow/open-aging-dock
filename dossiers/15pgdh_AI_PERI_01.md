# Audit IA — `AI_PERI_01 (para-COOH benzotriazole)` sur `HPGD (15-PGDH)`

- **Candidat** : `15pgdh_AI_PERI_01` · molecule **concue de novo** (source : `AI-Design / Antigravity`)
- **SMILES** : `O=C(O)c1ccc(CC2CCN(CC#Cc3ccc4[nH]nnc4c3)CC2)cc1`
- **InChIKey recalcule** : `TXAVDIYABHPAPJ-UHFFFAOYSA-N`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-10.105 kcal/mol`** (`-10.303` / `-9.906`)
- Dispersion inter-conformations : `0.397 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.191` · QED `0.6863`
- Contacts de poche : `18` dont `6` polaire(s)

## 2. Proprietes calculees (RDKit, cette session)

| Descripteur | Valeur |
|---|---|
| Masse moleculaire | `374.4` |
| cLogP (Crippen) | `2.96` |
| TPSA | `82.1 A^2` |
| Donneurs / accepteurs de liaison H | `2` / `4` |
| Liaisons rotatives | `4` |
| Fraction de carbones sp3 | `0.318` |
| QED recalcule | `0.6863` |
| Squelette de Murcko | `C(#Cc1ccc2[nH]nnc2c1)CN1CCC(Cc2ccccc2)CC1` |

Les regles de Lipinski et de Veber sont respectees. **Tanimoto au `SW033291`, l'inhibiteur canonique de la 15-PGDH : `0.106`** — la molecule ne ressemble pas a l'inhibiteur de reference de sa propre cible.

## 3. Motifs structuraux detectes

- amine tertiaire basique (N-alkyl piperidine)
- N-propargyle (N-CH2-C#C-) : pharmacophore MAO
- alcyne interne quelconque
- benzotriazole
- acide carboxylique aromatique
- aniline / NH aromatique

**Alertes du catalogue BRENK/PAINS** : `triple_bond`.

## 4. Le contre-criblage a raison, pour une fois

Ce candidat n'a **aucune mesure dans ChEMBL**, et c'est normal : il n'existe pas. C'est le seul cas, parmi les quelque 300 audits que j'ai rendus sur ce projet, ou `0 mesure` est une information vraie et non un artefact de requete. **Mais `0 mesure` ne veut pas dire `0 risque` — cela veut dire `0 information`, et le verdict doit donc etre construit autrement.**

## 4 bis. Analyse propre a ce candidat

**Cette molecule cumule trois signaux structuraux distincts, dont un que la serie a visiblement cherche a eliminer par la suite.**

**1. Le motif N-propargyle.** La molecule porte un enchainement `N-CH2-C#C-aryle` sur l'azote basique de la piperidine. **C'est le pharmacophore des inactivateurs suicides de la monoamine oxydase** — celui de la selegiline, de la rasagiline et de la pargyline (98 articles croisent `propargylamine` et `monoamine oxidase`). J'ai verifie par sous-structure que la selegiline et cette molecule partagent exactement ce motif. **Le risque n'est pas une affinite mais une inactivation covalente, qui ne se lit dans aucun tableau d'IC50 reversible.** C'est d'autant plus pertinent ici que j'ai deja documente, dans ce meme vivier, **huit coumarines inhibitrices de la MAO-B entre `0.912` et `9.772 nM`** : la cible est deja sur-representee.

**2. L'azote basique.** La piperidine N-alkylee est une amine tertiaire basique — j'ai confirme le motif par SMARTS. Avec un cLogP de `2.96`, cela fait un **cation amphiphile**, profil associe au blocage de hERG, a la liaison sigma et a la phospholipidose (144 articles). **Les trois molecules `alkyne-free` de la serie (`06`, `07`, `08`) remplacent cet azote basique par un azote d'amide, non basique** — j'ai verifie que le motif basique y disparait. **La serie a donc deja corrige ce point, et ce candidat est la version anterieure a la correction.**

**3. L'alerte `triple_bond` du catalogue BRENK**, levee sur cette molecule et absente des trois analogues sans alcyne.

**Son plus proche voisin reel est deja dans le vivier.** `CHEMBL115761`, a **`78.9 %`** de similarite, est un ligand du recepteur NMDA NR1 a `420 nM` — et il figure dans la liste des candidats du projet. Le generateur a donc produit un analogue proche d'une molecule qu'il avait sous les yeux.

**Pourquoi `UNCERTAIN_NEEDS_DATA` et non un rejet.** Aucune de ces trois alertes n'est une mesure. Un motif propargylamine *suggere* une inactivation de la MAO ; il ne la demontre pas, et l'alcyne interne arylsubstitue n'est pas le propargyle terminal de la selegiline. **Rejeter une molecule de novo sur des motifs serait aussi infonde que la declarer prometteuse sur un score d'amarrage.** Je recommande d'ajouter au panel ci-dessous **une mesure d'inhibition de la MAO-A et de la MAO-B avec preincubation**, qui est le seul moyen de distinguer une inhibition reversible d'une inactivation covalente.

## 5. Le resultat central de cet audit : le squelette n'est pas nouveau

**Les sept molecules de la serie `AI_PERI` sont baties sur une
4-benzylpiperidine.** C'est le pharmacophore canonique des antagonistes du
recepteur NMDA a sous-unite NR2B, dont le chef de file est l'**ifenprodil**
(658 articles sur PubMed croisent `ifenprodil` et `NR2B`/`GluN2B`).

**J'ai verifie ce que ce squelette porte, dans le vivier du projet lui-meme.**
J'ai cherche le motif `c1ccccc1-CH2-CH<piperidine>` parmi les 401 molecules
publiees :

| | |
|---|---|
| 4-benzylpiperidines du catalogue ayant des mesures | **27** |
| dont porteuses d'une activite NMDA / glutamate | **20** |
| dont sous `100 nM` sur un recepteur NMDA | **10** |
| meilleure valeur relevee | **`5.3 nM`** |

Les valeurs NMDA les plus basses du vivier, molecule par molecule :
`5.3`, `9`, `11`, `16`, `25`, `28`, `31`, `74`, `77`, `98 nM`.

**Et l'ifenprodil lui-meme est dans ChEMBL sous `CHEMBL305187`,
`max_phase = 2.0`, avec 381 mesures** : NR2B `Ki = 5.8 nM`, mais aussi
**sigma-1 `Ki = 1.02 nM`**, **TSPO `0.73 nM`** et **EBP / sterol-isomerase
`2.71 nM`**. Le squelette ne porte donc pas une activite, mais une grappe :
NR2B, sigma-1 et la voie de biosynthese du cholesterol. J'avais deja releve,
dans ce meme vivier, `CHEMBL4301160` et `CHEMBL4301159` — **deux
4-benzylpiperidines a sigma-1 `31` et `75 nM`**.

**Le filtre de nouveaute ne voit rien de tout cela.** Les 27 molecules du
catalogue portant ce squelette ont toutes un `max_tanimoto` **sous le seuil de
`0.40`** (mediane `0.203`, maximum `0.318`). C'est logique et c'est le defaut :
**le filtre compare aux actifs connus de la 15-PGDH, et a eux seuls.** Une
serie massivement caracterisee sur une *autre* cible passe donc pour nouvelle.
**Trois de ces 4-benzylpiperidines ont deja recu un verdict
`PROMISING_NOVEL`** — dont `CHEMBL114823`, qui est un ligand NMDA a `320 nM`
et qui se trouve etre, precisement, le plus proche voisin reel de deux
molecules de cette serie de novo.

## 6. Ce que cela implique pour le generateur de novo

Les molecules `AI_PERI` ont leurs plus proches voisins reels **dans le vivier
du projet lui-meme**, a des similarites de `74` a `84 %` :

| Molecule de novo | Voisin reel | Similarite | Ce que porte le voisin |
|---|---|---|---|
| `AI_PERI_08` | `CHEMBL124873` | **`84.3 %`** | **NR2B `IC50 = 16 nM`**, NMDA `18 nM` |
| `AI_PERI_04` | `CHEMBL114823` | `81.4 %` | NMDA NR1 `320 nM` |
| `AI_PERI_01` | `CHEMBL115761` | `78.9 %` | NMDA NR1 `420 nM` |
| `AI_PERI_05` | `CHEMBL114823` | `77.0 %` | NMDA NR1 `320 nM` |
| `AI_PERI_02` | `CHEMBL115761` | `74.6 %` | NMDA NR1 `420 nM` |

**Les trois voisins sont deja dans le vivier du projet.** Autrement dit, le
generateur a produit des analogues proches de molecules qu'il avait sous les
yeux, et le chemotype qu'il a amplifie est celui des antagonistes du NR2B.
**Ce n'est pas un reproche a la conception — c'est le comportement attendu d'un
generateur conditionne par un vivier —, mais cela signifie que le score de
nouveaute annonce (`0.18` a `0.32`) mesure la distance a la mauvaise
reference.**

**Recommandation, et c'est la plus importante de cet audit :** calculer le
Tanimoto maximal **contre l'ensemble de ChEMBL**, et non contre les seuls
actifs connus de la cible. Une recherche de similarite par l'API ChEMBL coute
une requete par molecule. Pour cette serie, elle aurait suffi a faire
apparaitre `CHEMBL124873` et son NR2B a `16 nM`.

## 7. Pourquoi le NR2B serait disqualifiant, s'il etait confirme

Les antagonistes du NR2B produisent des effets psychotomimetiques, dissociatifs
et des troubles cognitifs (202 articles), et la classe des antagonistes NMDA
porte un risque de neurotoxicite documente (170 articles). **En prevention
chronique chez des sujets ages — population la plus exposee a la confusion et
aux chutes — c'est une contre-indication.** Le NR2B est de plus exprime a la
jonction neuromusculaire et dans le muscle squelettique (51 articles), ce qui
en ferait aussi un confondant du critere d'efficacite.

## 8. Ce que je ne dis pas

**Je n'affirme pas que ces molecules sont actives sur le NR2B.** Aucune mesure
n'existe, et l'affinite NR2B de la serie ifenprodil depend fortement des
substituants : l'ifenprodil porte un amino-alcool benzylique que ces molecules
n'ont pas. **Je dis que le squelette appartient a une serie massivement
caracterisee sur une autre cible, que le filtre de nouveaute du projet ne peut
structurellement pas le detecter, et que la question doit etre tranchee par une
mesure et non par un score.**

## 9. Les donnees qui leveraient l'incertitude

Par ordre de cout croissant, et toutes realisables :

1. **Un test de liaison NR2B** (`GRIN1/GRIN2B`), en premier, parce que c'est
   l'hypothese que le squelette impose. Un seul point de concentration a
   `1 uM` suffirait a trancher.
2. **Un test de liaison sigma-1**, porte par le meme squelette chez
   l'ifenprodil (`1.02 nM`) et deja mesure a `31 nM` sur une
   4-benzylpiperidine du vivier.
3. **Une mesure directe d'inhibition de la 15-PGDH** — l'activite recherchee,
   qui n'a jamais ete mesuree sur aucune de ces molecules : le score
   d'amarrage est une prediction, pas un resultat.
4. **Un panel hERG et un test de phospholipidose**, justifies par le caractere
   de cation amphiphile du squelette (144 articles croisent cation amphiphile
   et phospholipidose).
5. **Un test de viabilite cellulaire**, sans lequel aucune lecture
   fonctionnelle ne sera interpretable.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Descripteurs et motifs calcules localement avec RDKit ; similarites et bioactivites des voisins obtenues par interrogation live de ChEMBL pendant cette session ; affirmations mecanistiques verifiees par comptage PubMed. Aucune valeur n'est citee de memoire.*