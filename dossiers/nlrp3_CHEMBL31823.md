## Un antagoniste de l'ocytocine dans la bande morte du seuil

| cible | valeur |
|---|---|
| Oxytocin receptor (OXTR) | **398.11 nM** |

Le seuil du projet est 100 nM ; cette valeur est au-dessus. Elle n'est pas pour
autant negligeable.

### Deux raisons de ne pas conclure

**1. La bande morte.** Entre 100 et 1000 nM, le protocole n'a pas de regle. Une
affinite de 400 nM sur un recepteur hormonal n'est ni disqualifiante ni
rassurante : elle depend entierement de l'exposition visee, que le projet ne
specifie nulle part.

**2. La selectivite manquante.** OXTR est tres homologue des recepteurs de la
**vasopressine V1a, V1b et V2**. Un antagoniste OXTR a 400 nM a une probabilite
elevee d'activite V1a/V2 du meme ordre — ce qui toucherait la pression
arterielle et la diurese. **Aucune mesure vasopressine ne figure dans ChEMBL
pour cette molecule.**

### Serie

`CHEMBL31823` et `CHEMBL32740` partagent le meme squelette de Murcko
(indole-carboxamide porte sur une piperidine benzoxazolone) et figurent tous
deux dans ce lot, a **398** et **126 nM**. Celle-ci est la moins puissante des
deux.

### Ce qu'il faudrait

Un panel V1a / V1b / V2. Une seule plaque.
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
