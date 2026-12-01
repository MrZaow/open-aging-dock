# Audit IA - `CHEMBL39865` sur `15-PGDH`

- **Candidat** : `15pgdh_CHEMBL39865` - ChEMBL37, phase annoncee `Catalog`
- **InChIKey recalcule depuis le SMILES** : `NNOISTKKYFQVRV-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

| grandeur | valeur |
|---|---|
| consensus | `-10.134 kcal/mol` |
| conformation 1 (`9PFL`) | `-10.311` |
| conformation 2 (`9PFM`) | `-9.957` |
| contacts | `14`, dont `2` polaires |
| Tanimoto max annonce | `0.2877` |
| QED | `0.6623` |

## 2. Identite resolue (verifiee cette session)

- **InChIKey exact** -> **`CHEMBL39865`**, sans nom, `max_phase = None`,
  **aucun mecanisme declare**.

## 3. Bioactivites - 2 mesures, 0 cible en nM

| Mesure | Valeur | Unite | Organisme | Essai |
|---|---|---|---|---|
| Glucose normalisation | **`100.0`** | **`%`** | *Mus musculus* | % de normalisation du glucose **relatif a la ciglitazone** |
| Glucose normalisation | `28.0` | **`%`** | *Mus musculus* | idem |

> **`100 %` de l'effet de la ciglitazone.** Ce n'est pas un analogue faible :
> c'est un sensibilisateur a l'insuline aussi efficace que le prototype de la
> classe, dans le modele ou il a ete teste.

## La serie oxazolidinedione, troisieme membre rencontre

Ce candidat n'est pas isole. Trois molecules de la **meme serie** sont entrees
dans la file d'audit :

| candidat | cible docke | tete | normalisation du glucose / ciglitazone |
|---|---|---|---|
| `nlrp3_CHEMBL36383` | NLRP3 | 2,4-oxazolidinedione C5 | `91 %` et `64 %` |
| `15pgdh_CHEMBL39975` | 15-PGDH | 2,4-oxazolidinedione C5 | `75 %` et `13 %` |
| `15pgdh_CHEMBL39865` | 15-PGDH | 2,4-oxazolidinedione C5 | **`100 %`** et `28 %` |

Tanimoto entre les deux membres 15-PGDH : **`0.738`**. Les trois portent le
motif `[CX4]C1OC(=O)NC1=O` et les deux membres 15-PGDH portent en plus le meme
5-methyl-2-phenyloxazole.

**Les trois ont `0` cible quantifiee en nM.** Pour le contre-criblage du projet,
qui ne lit que les valeurs en nM, les trois sont vierges. Leur seule donnee est
un pourcentage, et ce pourcentage nomme son comparateur : la **ciglitazone**,
prototype des thiazolidinediones agonistes de PPARgamma. `J Med Chem` 2002
(**PMID 11906293**) decrit precisement cette serie : *"Novel 5-substituted
2,4-thiazolidinedione and 2,4-oxazolidinedione derivatives as insulin
sensitizers with antidiabetic activities"*.

> Une serie entiere de sensibilisateurs a l'insuline traverse le filtre parce que
> ses donnees sont en pourcentage. C'est le meme angle mort que le YM-201636
> (920 mesures en `%`, 5 en nM) signale dans un lot precedent.

## 4. Analyse

Tout ce qui est dit pour `CHEMBL39975` vaut ici, en plus net : la molecule
atteint la pleine efficacite du comparateur. Elle est de surcroit celle des trois
dont l'empreinte est la plus proche de la ciglitazone (`0.288`), et le projet
l'annonce pourtant a `max_tanimoto = 0.2877` - c'est-a-dire que **le chiffre de
nouveaute du projet est, pour cette molecule, presque exactement sa similarite a
la ciglitazone**, sans que personne ne s'en avise.

Son score d'amarrage (`-10.134`) est tres proche de celui de son jumeau de serie
(`-10.659`), ce qui est attendu pour deux molecules a `0.738` de similarite et
constitue une verification de coherence de plus.

## 5. Ce qui est propre

Aucune alerte PAINS ni BRENK. `MW 392.4`, `logP 3.45`, `TPSA 90.7`, `rotB 7`.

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

