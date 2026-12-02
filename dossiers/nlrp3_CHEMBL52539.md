## Le second membre d'une paire de ligands sodiques faibles

| cible | valeur |
|---|---|
| Sodium channel alpha subunits, brain (types I, II, III) | **5 300 nM** |

5.3 micromolaires : faible. Je ne rejette pas.

### Meme reserve que son jumeau

`CHEMBL51777`, present dans le meme lot, partage le squelette de Murcko et
mesure **2.6 uM** sur la meme cible. Les deux ne different que par le
carboxamide terminal.

| | `CHEMBL51777` | `CHEMBL52539` |
|---|---|---|
| canal sodique | 2 600 nM | 5 300 nM |
| score d'amarrage | `-9.870` | `-9.700` |
| ecart | | **0.170 kcal/mol** |

Un facteur 2 de puissance biologique pour `0.170 kcal/mol` d'ecart de score,
soit moins de la moitie du bruit inter-conformations. Le classement ne resout
pas cette difference.

### La mesure manquante

**Aucune mesure hERG.** Le chimiotype — amine basique sur un systeme
lipophile fluore — est precisement celui qui y est sensible.

### Ce qu'il faudrait

Un essai hERG sur les deux molecules de la paire, pas seulement sur l'une.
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
