## Un antagoniste de l'ocytocine a 26 nM du seuil

| cible | valeur |
|---|---|
| Oxytocin receptor (OXTR) | **125.89 nM** |

Le seuil de disqualification du projet est **100 nM**. Cette mesure est a
**125.89 nM**, soit un ecart de 26 nM — environ un cinquieme de la valeur.

### Pourquoi cela compte plus qu'il n'y parait

Une mesure d'IC50 issue d'un essai de liaison unique porte typiquement une
incertitude d'un facteur 2 a 3 entre laboratoires. **Un ecart de 26 % au seuil
est inferieur a la reproductibilite de la mesure elle-meme.**

Le seuil binaire du projet traite donc cette molecule comme propre, alors que
la meme experience refaite ailleurs pourrait la rendre disqualifiante.

### Meme reserve que pour son jumeau

Aucune mesure sur les recepteurs de la vasopressine, homologues proches, ne
figure dans ChEMBL.

### Ce qu'il faudrait

Une replication de l'IC50 OXTR, et un panel vasopressine.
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
