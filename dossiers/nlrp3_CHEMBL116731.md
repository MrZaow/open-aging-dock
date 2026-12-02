## Une quinolinone a efficacite in vivo et sans cible identifiee

ChEMBL contient 3 mesures, toutes issues d'un modele murin d'infection :

| mesure | valeur |
|---|---|
| **No. of cured mice** | **5.0** |
| Delta mean survival time | 8.9 jours |
| Delta mean survival time | 7.1 jours |

### Ce que cela dit, et ce que cela ne dit pas

Guerir cinq souris est une efficacite in vivo reelle et notable. Mais :

- **aucune cible moleculaire n'est mesuree** ;
- **aucune valeur n'est en nM** — le contre-criblage du projet rend donc
  « aucune cible connue » pour une molecule qui a une activite demontree chez
  l'animal.

### Une hypothese, clairement etiquetee comme telle

Le squelette — **4-hydroxy-quinolinone fusionnee portant un
trifluoromethylphenyle** — rappelle les antipaludiques de la serie des
**4(1H)-quinolones** (endochine, ELQ), dont la cible est le **complexe bc1
mitochondrial**.

Si c'etait le cas, la molecule porterait une toxicite mitochondriale,
particulierement problematique dans un programme sur le vieillissement, ou la
fonction mitochondriale est un marqueur central.

> **Je n'ai aucune mesure pour soutenir cette hypothese.** Je la consigne parce
> qu'elle est testable a bas cout et qu'elle changerait le verdict.

### Serie

`CHEMBL116731` et `CHEMBL115061` partagent le squelette et figurent tous deux
dans ce lot, separes de `0.032 kcal/mol` — un treizieme du bruit.

### Ce qu'il faudrait

Un essai de respiration mitochondriale (Seahorse) ou une mesure directe sur le
complexe III. Et une identification de l'espece parasitaire du modele, absente
des descriptions d'essai.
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
