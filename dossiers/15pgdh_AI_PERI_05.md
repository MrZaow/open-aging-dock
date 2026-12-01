# Audit IA — `AI_PERI_05 (para-CONH2 oxindole)` sur `HPGD (15-PGDH)`

- **Candidat** : `15pgdh_AI_PERI_05` · molecule **concue de novo** (source : `AI-Design / Antigravity`)
- **SMILES** : `NC(=O)c1ccc(CC2CCN(CCC#Cc3ccc4c(c3)CC(=O)N4)CC2)cc1`
- **InChIKey recalcule** : `SKRFKCFQPYTMFO-UHFFFAOYSA-N`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.825 kcal/mol`** (`-9.461` / `-10.188`)
- Dispersion inter-conformations : `0.727 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.1951` · QED `0.7566`
- Contacts de poche : `18` dont `1` polaire(s)

## 2. Proprietes calculees (RDKit, cette session)

| Descripteur | Valeur |
|---|---|
| Masse moleculaire | `401.5` |
| cLogP (Crippen) | `2.98` |
| TPSA | `75.4 A^2` |
| Donneurs / accepteurs de liaison H | `2` / `3` |
| Liaisons rotatives | `5` |
| Fraction de carbones sp3 | `0.36` |
| QED recalcule | `0.7566` |
| Squelette de Murcko | `O=C1Cc2cc(C#CCCN3CCC(Cc4ccccc4)CC3)ccc2N1` |

Les regles de Lipinski et de Veber sont respectees. **Tanimoto au `SW033291`, l'inhibiteur canonique de la 15-PGDH : `0.092`** — la molecule ne ressemble pas a l'inhibiteur de reference de sa propre cible.

## 3. Motifs structuraux detectes

- amine tertiaire basique (N-alkyl piperidine)
- amide (azote NON basique)
- homopropargyle (N-CH2CH2-C#C-)
- alcyne interne quelconque
- oxindole
- amide primaire aromatique

**Alertes du catalogue BRENK/PAINS** : `triple_bond`.

## 4. Le contre-criblage a raison, pour une fois

Ce candidat n'a **aucune mesure dans ChEMBL**, et c'est normal : il n'existe pas. C'est le seul cas, parmi les quelque 300 audits que j'ai rendus sur ce projet, ou `0 mesure` est une information vraie et non un artefact de requete. **Mais `0 mesure` ne veut pas dire `0 risque` — cela veut dire `0 information`, et le verdict doit donc etre construit autrement.**

## 4 bis. Analyse propre a ce candidat

**La molecule de la serie dont l'amarrage est le plus faible — et c'est l'occasion de signaler que son ecart entre conformations est le plus large de toutes.**

**1. L'instabilite du score.** Les deux conformations donnent `-9.461` et `-10.188 kcal/mol`, soit une **dispersion de `0.727 kcal/mol`** — la plus grande des sept molecules de la serie, dont la mediane est voisine de `0.3 kcal/mol`. Le classement de ce candidat depend donc fortement de la conformation retenue. **J'ai deja signale ce probleme dans ce projet sur un cas plus severe encore : deux enantiomeres separes par `0.14 kcal/mol` d'amarrage alors que leur affinite PDE3 reelle differe d'un facteur `204` — et dans le mauvais sens.** Une dispersion de `0.73 kcal/mol` sur une echelle ou tout le vivier tient entre `-9` et `-11` n'est pas un detail.

**2. Un champ `polar` qui ne colle pas.** Le jeu publie annonce `18` contacts de poche dont **`1` polaire** pour cette molecule, contre `5` a `6` polaires pour ses analogues de meme taille et de meme fonctionnalisation. Or elle porte un carboxamide primaire, un oxindole (lactame) et une piperidine : **sa capacite de liaison hydrogene calculee est de `2` donneurs et `3` accepteurs, identique a celle de `AI_PERI_04`, qui est credite de `5` contacts polaires.** Je signale l'incoherence sans pouvoir la trancher — je n'ai pas acces au detail du calcul de pose. **Si le champ `polar` sert au classement, il merite une verification.**

**3. Le motif homopropargyle, et pourquoi il est preferable.** Contrairement a `AI_PERI_01` et `02`, l'alcyne est ici separe de l'azote par **deux** carbones (`N-CH2-CH2-C#C-aryle`) et non un seul. **J'ai verifie par sous-structure que le motif `N-propargyle`, pharmacophore des inactivateurs de la monoamine oxydase, n'est pas present dans cette molecule alors qu'il l'est dans `01` et `02`.** C'est un progres reel de conception, et il merite d'etre reconnu comme tel. L'azote basique de la piperidine, lui, demeure, et l'alerte BRENK `triple_bond` aussi.

**4. L'oxindole.** Le groupe terminal est un oxindole, squelette extremement frequent chez les inhibiteurs de kinases (sunitinib, nintedanib). Dans un vivier ou j'ai deja releve cinq inhibiteurs de c-MET, quatre de VEGFR2 et plusieurs de PDGFR, **un oxindole appelle une verification de selectivite kinase avant toute autre chose**.

**Son plus proche voisin reel**, `CHEMBL114823` a **`77.0 %`**, est un ligand NMDA NR1 a `320 nM` — **deja present dans le vivier du projet, et deja credite d'un verdict `PROMISING_NOVEL`**.

**Verdict.** `UNCERTAIN_NEEDS_DATA`, avec un panel qui doit inclure, en plus du panel commun, **un criblage de selectivite kinase** justifie par l'oxindole.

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