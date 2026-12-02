## Le jumeau inactif d'une quinolinone antiparasitaire

ChEMBL contient 3 mesures, toutes in vivo :

| mesure | valeur |
|---|---|
| Delta mean survival time | **0.4 jour** |
| Delta mean survival time | **0.2 jour** |
| Delta mean survival time | **0.0 jour** |

### Le point le plus interessant de ce dossier

Cette molecule partage son squelette de Murcko avec `CHEMBL116731`, presente
dans le meme lot de 40. Les deux ne different que par la substitution
peripherique.

| | `CHEMBL116731` | `CHEMBL115061` |
|---|---|---|
| souris gueries | **5** | *(non rapporte)* |
| gain de survie | **+8.9 j** | **+0.0 a +0.4 j** |
| **score d'amarrage** | `-9.928` | `-9.896` |
| ecart | | **0.032 kcal/mol** |

> Deux analogues proches, dont l'un guerit cinq souris et l'autre ne fait rien,
> sont separes par **0.032 kcal/mol** — soit **un treizieme** du bruit
> inter-conformations mesure sur ce jeu (0.425 kcal/mol).

C'est une illustration directe de ce que le score ne resout pas : il ne
distingue pas deux molecules que la biologie separe totalement. Rien n'indique
que la cible soit la meme — mais rien ne permet non plus au classement
d'exprimer la difference.

### Verdict

Je ne rejette pas : il n'y a aucune responsabilite documentee, et la molecule
est inactive dans le seul essai ou elle a ete testee. Je ne valide pas non
plus : `logP 5.43`, une violation de Lipinski, zero cible moleculaire, zero
article PubMed.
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
