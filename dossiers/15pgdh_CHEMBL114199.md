# Audit IA - `CHEMBL114199` sur `15-PGDH`

- **Candidat** : `15pgdh_CHEMBL114199` - ChEMBL37, phase annoncee `Catalog`
- **InChIKey recalcule depuis le SMILES** : `UJNRBVZSCOAMLG-UHFFFAOYSA-N`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage (jeu publie du projet)

| grandeur | valeur |
|---|---|
| consensus | `-9.989 kcal/mol` |
| conformation 1 (`9PFL`) | `-10.123` |
| conformation 2 (`9PFM`) | `-9.856` |
| contacts | **`19`**, dont `2` polaires |
| Tanimoto max annonce | `0.284` |
| QED | `0.6529` |

`19` contacts de poche est **le plus grand nombre des 9**, ce qui traduit une
molecule allongee occupant bien le site - et aussi, mecaniquement, une molecule
lipophile.

## 2. Identite resolue (verifiee cette session)

- **InChIKey exact** -> **`CHEMBL114199`**, sans nom, **aucun mecanisme declare**.

## 3. Bioactivites - 2 mesures, 1 cible en nM

| Cible | Mesure | Valeur | Essai |
|---|---|---|---|
| Low-density lipoprotein receptor | `EC50` | `2000 nM` | concentration a la moitie de la regulation maximale du recepteur LDL |
| HepG2 | `Activity` | `111 %` | regulation a la hausse du recepteur LDL in vitro |

> **Aucune cible sous `100 nM`** : `2000 nM` est vingt fois au-dessus.

## 4. Pourquoi je ne conclus pas

**Pour :** `2 micromolaires` est une activite faible, du niveau que l'on tolere.
Aucune alerte PAINS ni BRENK. Le motif est un amide d'acide nicotinique relie a
une cetone aryle-alkyle, sans groupe reactif.

**Contre, deux points :**

1. **La nature de l'activite.** Ce n'est pas une liaison a une cible inerte :
   c'est une **regulation a la hausse du recepteur des LDL dans l'hepatocyte**,
   mesuree fonctionnellement (`111 %` sur HepG2). C'est une modulation du
   metabolisme lipidique hepatique. Un programme 15-PGDH dont les criteres sont
   metaboliques et musculaires y trouverait une source de confusion, meme a
   `2 micromolaires`, si l'exposition hepatique est forte - et elle le sera, vu
   ce qui suit.

2. **`logP 5.58`.** Au-dela du seuil de `5` de la regle de Lipinski, avec
   `rotB 7` et `MW 364.5`. C'est un composes lipophile et flexible, donc sujet a
   une accumulation tissulaire, a une liaison plasmatique elevee et a une
   promiscuite de liaison non mesuree ici.

## 5. Ce qu'il faudrait pour trancher

1. Un panel de contre-criblage, en incluant les cibles du metabolisme lipidique
   voisines (ACAT, HMG-CoA reductase, PCSK9).
2. Une mesure de liaison plasmatique et de clairance hepatique, absentes.
3. Une mesure d'engagement sur la 15-PGDH.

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

