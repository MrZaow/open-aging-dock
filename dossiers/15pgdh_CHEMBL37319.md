# Audit IA - `CHEMBL37319` sur `15-PGDH`

- **Candidat** : `15pgdh_CHEMBL37319` - ChEMBL37, phase annoncee `Catalog`
- **InChIKey recalcule depuis le SMILES** : `HYOPCKMCZXIRJW-BBRMVZONSA-N`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage (jeu publie du projet)

| grandeur | valeur |
|---|---|
| consensus | `-10.334 kcal/mol` |
| conformation 1 (`9PFL`) | `-10.395` |
| conformation 2 (`9PFM`) | `-10.273` |
| contacts | `12`, dont `2` polaires |
| Tanimoto max annonce | `0.2424` |
| QED | **`0.8141`** |

Ecart entre conformations de `0.122` seulement : **c'est le candidat le plus
stable du lot d'une conformation a l'autre**, ce qui est en sa faveur.

## 2. Identite resolue (verifiee cette session)

- **InChIKey exact** -> **`CHEMBL37319`**, sans nom, **aucun mecanisme declare**.
- La stereochimie est definie (`BBRMVZONSA`) : c'est un enantiomere precis, le
  `cis`-(1S,4R) ou son image, pas un melange.

## 3. Bioactivites - 3 mesures, 3 cibles en nM

| Cible | Mesure | Valeur |
|---|---|---|
| Norepinephrine transporter | `IC50` | `3500 nM` |
| Sodium-dependent serotonin transporter | `IC50` | `4100 nM` |
| Sodium-dependent dopamine transporter | `IC50` | `4700 nM` |

Essais : inhibition de la recapture sur preparations synaptosomales de rat.

> **Aucune cible sous `100 nM`.** La plus puissante est `35` fois au-dessus du
> seuil.

## 4. Pourquoi je ne conclus pas

**Pour :** les trois affinites sont faibles et, surtout, **egales entre elles a
un facteur `1.34` pres**. Une inhibition aussi plate des trois transporteurs
ressemble davantage a un effet de surface lipophile (`logP 4.63`) qu'a une
reconnaissance moleculaire. Aucune alerte PAINS ni BRENK, `QED 0.814`, `rotB 1` :
molecule tres rigide, donc une pose d'amarrage plus fiable que la moyenne.

**Contre :** le squelette est celui de la **sertraline**. La molecule est une
`4-(3-trifluoromethylphenyl)-1,2,3,4-tetrahydronaphtalen-1-amine` ; la sertraline
est la `4-(3,4-dichlorophenyl)-N-methyl-tetrahydronaphtalen-1-amine`. Tanimoto
Morgan contre la sertraline : **`0.333`**, et le squelette de Murcko est
**identique** (`c1ccc(C2CCCc3ccccc32)cc1`). La seule difference fonctionnelle est
l'amine primaire au lieu de la methylamine, et le substituant aryle.

C'est donc un analogue direct d'un ISRS commercialise, avec une activite
transporteur reelle quoique faible. Le `TPSA` de `26.0` et l'amine primaire
basique en font un composes qui **franchira la barriere hemato-encephalique**.

## 5. Ce qu'il faudrait pour trancher

1. Savoir si des analogues plus puissants de cette serie existent - la question
   n'est pas « ce composes est-il actif » mais « quelle est la marge avant que la
   serie ne le devienne ».
2. Un contre-criblage CNS plus large que les trois transporteurs.
3. Une mesure d'engagement sur la 15-PGDH, inexistante.

## Annexe - ce que la paire appariee de ce lot revele sur le consensus

Ce lot contient deux molecules quasi identiques, `CHEMBL120180` et
`CHEMBL118535` : meme squelette thieno-tetrahydropyridine, meme carboxamide,
meme cible, meme puissance (`20.2` contre `28 nM`). Tanimoto Morgan entre elles :
**`0.667`**. Elles ne different que par la position du cyclohexyle sur l'amide.

Le projet les a amarrees toutes les deux. Leurs scores :

| | `9PFL` (conf. 1) | `9PFM` (conf. 2) | consensus (moyenne) |
|---|---|---|---|
| `CHEMBL120180` | `-9.641` | **`-10.641`** | `-10.141` |
| `CHEMBL118535` | **`-10.197`** | `-9.952` | `-10.075` |
| ecart | `0.556` en faveur de 118535 | `0.689` en faveur de 120180 | `0.066` |

**Les deux conformations classent ces deux molecules quasi identiques dans
l'ordre inverse l'une de l'autre.** Sous `9PFL` seul, `118535` devance `120180`
de `0.556 kcal/mol` ; sous `9PFM` seul, `120180` devance `118535` de
`0.689 kcal/mol`. La moyenne les rapproche a `0.066`, mais uniquement parce que
les deux erreurs se compensent.

C'est un **controle interne gratuit** : quand deux molecules a `0.667` de
similarite, de meme cible et de meme puissance, recoivent des classements
opposes selon la conformation, l'ecart mesure le bruit de l'amarrage, pas une
difference reelle. Le vivier contient d'autres paires appariees de ce type ;
les passer en revue donnerait une estimation du bruit **sans amarrer une seule
molecule de plus**, et dirait si le debat `9PFL` seul contre moyenne porte sur
du signal ou sur de la dispersion.

