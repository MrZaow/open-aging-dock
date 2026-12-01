# Audit IA — `AI_PERI_02 (para-CONH2 benzotriazole)` sur `HPGD (15-PGDH)`

- **Candidat** : `15pgdh_AI_PERI_02` · molecule **concue de novo** (source : `AI-Design / Antigravity`)
- **SMILES** : `NC(=O)c1ccc(CC2CCN(CC#Cc3ccc4[nH]nnc4c3)CC2)cc1`
- **InChIKey recalcule** : `NDMYXQODYIZVNQ-UHFFFAOYSA-N`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-10.195 kcal/mol`** (`-10.482` / `-9.908`)
- Dispersion inter-conformations : `0.574 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.186` · QED `0.6874`
- Contacts de poche : `18` dont `6` polaire(s)

## 2. Proprietes calculees (RDKit, cette session)

| Descripteur | Valeur |
|---|---|
| Masse moleculaire | `373.5` |
| cLogP (Crippen) | `2.36` |
| TPSA | `87.9 A^2` |
| Donneurs / accepteurs de liaison H | `2` / `4` |
| Liaisons rotatives | `4` |
| Fraction de carbones sp3 | `0.318` |
| QED recalcule | `0.6874` |
| Squelette de Murcko | `C(#Cc1ccc2[nH]nnc2c1)CN1CCC(Cc2ccccc2)CC1` |

Les regles de Lipinski et de Veber sont respectees. **Tanimoto au `SW033291`, l'inhibiteur canonique de la 15-PGDH : `0.094`** — la molecule ne ressemble pas a l'inhibiteur de reference de sa propre cible.

## 3. Motifs structuraux detectes

- amine tertiaire basique (N-alkyl piperidine)
- amide (azote NON basique)
- N-propargyle (N-CH2-C#C-) : pharmacophore MAO
- alcyne interne quelconque
- benzotriazole
- amide primaire aromatique
- aniline / NH aromatique

**Alertes du catalogue BRENK/PAINS** : `triple_bond`.

## 4. Le contre-criblage a raison, pour une fois

Ce candidat n'a **aucune mesure dans ChEMBL**, et c'est normal : il n'existe pas. C'est le seul cas, parmi les quelque 300 audits que j'ai rendus sur ce projet, ou `0 mesure` est une information vraie et non un artefact de requete. **Mais `0 mesure` ne veut pas dire `0 risque` — cela veut dire `0 information`, et le verdict doit donc etre construit autrement.**

## 4 bis. Analyse propre a ce candidat

**La variante amide primaire de `AI_PERI_01` : meilleure en physico-chimie, identique en alertes structurales.**

Cette molecule est le `para`-carboxamide la ou `AI_PERI_01` porte un `para`-acide carboxylique ; tout le reste est commun, et les deux sont a **Tanimoto `0.847`** l'une de l'autre. **Le remplacement est un progres reel et je le dis :** l'acide carboxylique de `01` est ionise au pH physiologique, ce qui penalise la permeabilite membranaire et la penetration cellulaire ; le carboxamide ne l'est pas. Le cLogP passe de `2.96` a `2.36` et la TPSA de `82.1` a `87.9 A^2`, un deplacement vers un meilleur equilibre.

**Mais les trois alertes de `01` sont intactes** : le motif **`N-CH2-C#C-aryle`** (pharmacophore d'inactivation de la monoamine oxydase, 98 articles), l'**azote basique de la piperidine** faisant de la molecule un cation amphiphile, et l'alerte **`triple_bond`** du catalogue BRENK. **Le changement a porte sur le substituant terminal, pas sur le coeur qui porte le risque.**

**Un point de methode sur le benzotriazole.** Le groupe terminal est un 1H-benzotriazole, present aussi dans `01`, `06` et `07`. Ce motif est un inhibiteur de corrosion d'usage industriel massif et un contaminant environnemental etudie pour sa toxicite (177 articles croisent `benzotriazole` et toxicite ou mutagenicite). **Le catalogue BRENK ne le signale pas**, et je ne le compte donc pas comme une alerte formelle — je le signale comme un point a verifier, car un cycle azole NH acide a ce point d'ancrage est aussi un chelateur de metaux potentiel, source classique de faux positifs enzymatiques.

**Son plus proche voisin reel**, `CHEMBL115761` a **`74.6 %`**, est un ligand NMDA NR1 a `420 nM` deja present dans le vivier du projet.

**Verdict.** `UNCERTAIN_NEEDS_DATA`. La molecule est bien construite — pas d'alerte PAINS, Lipinski et Veber respectes, QED `0.687` — et son amarrage est le meilleur des quatre analogues a alcyne. **Mais rien n'a ete mesure, ni sur la cible ni ailleurs, et le squelette appartient a une classe pharmacologique connue que le filtre de nouveaute du projet ne peut pas voir.**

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