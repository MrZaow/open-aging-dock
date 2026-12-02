## Un inhibiteur double 5-LOX / COX, faible mais sur la voie etudiee

| cible | valeur |
|---|---|
| Polyunsaturated fatty acid 5-lipoxygenase | **1 400 nM** |
| Cyclooxygenase | **3 500 nM** |

### Lecture

Les deux valeurs sont micromolaires ou proches, donc faibles. Je ne rejette
pas.

Mais elles designent **les deux branches de la cascade de l'acide
arachidonique** : la 5-LOX produit les leucotrienes, la COX les prostaglandines.
Le programme porte sur la **15-PGDH**, qui degrade la **PGE2**, produit terminal
de la branche COX.

Un inhibiteur double 5-LOX/COX, meme faible, **deplace le flux eicosanoide
entier**. Toute mesure de PGE2 faite sur cette molecule melangerait un effet
15-PGDH hypothetique et un effet COX reel.

### Serie

Trois molecules de ce lot (`CHEMBL61952`, `CHEMBL59756`, `CHEMBL60499`) portent
la meme alerte BRENK `beta-keto/anhydride` et des carboxamides sur des systemes
polycycliques fusionnes proches. Elles ont des scores de `-9.842`, `-9.754` et
`-9.730` — **0.112 kcal/mol d'amplitude**, soit le quart du bruit.

### Ce qu'il faudrait

Une mesure de selectivite COX-1 / COX-2 et une mesure 15-PGDH directe. La
seconde trancherait tout.
### Annexe — cette molecule appartient a une serie presente dans le meme lot

Plusieurs membres du meme squelette de Murcko figurent parmi les 40 candidats
de cette vague. Ils partagent la meme pharmacologie et sont separes par des
ecarts de score inferieurs au bruit inter-conformations que j'ai mesure sur ce
jeu de donnees (0.425 kcal/mol mediane).

Le classement ne les distingue donc pas : ce qui les distingue est leur
chimie, et elle est commune.

### Reserve commune a tout ce lot

Aucune des 40 molecules de cette vague n'a de verdict de dynamique
moleculaire : `md_verdict` est nul pour toutes. L'evaluation repose
entierement sur le score d'amarrage.

Sur ce jeu, l'ecart entre les deux conformations vaut en mediane
0.425 kcal/mol, et les 40 candidats s'etalent sur 1.30 kcal/mol au total.
L'ordre a l'interieur du lot n'est pas resolu.
