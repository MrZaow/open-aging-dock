## Un 4-azasteroide — inhibiteur de la 5-alpha-reductase a 100 pM

Cette molecule porte le squelette **4-azasteroide**, le pharmacophore du
finasteride et du dutasteride : un noyau sterane dont le cycle A est une
lactame insaturee, porteur d'un carboxamide en 17.

ChEMBL le confirme sans ambiguite :

| cible | IC50 |
|---|---|
| **3-oxo-5-alpha-steroid 4-dehydrogenase 2** (5-alpha-reductase de type 2) | **0.1 nM** |

### Pourquoi c'est disqualifiant

L'inhibition de la 5-alpha-reductase a 100 picomolaires est une intervention
endocrinienne majeure et durable : suppression de la dihydrotestosterone,
effets sexuels et thymiques documentes, et pour le dutasteride un effet
persistant apres arret du fait d'une demi-vie de plusieurs semaines.

Pour un programme de longevite, qui suppose une exposition de longue duree chez
des sujets ages, une molecule a 0.1 nM sur un axe hormonal est hors de
discussion, quelle que soit son affinite pour NLRP3.

### Le point methodologique

Cette molecule est le **troisieme membre du meme squelette** present dans ce
lot de 40. Les trois ont la meme cible a la meme puissance.

Les trois sont classes a `-10.055`, `-9.994` et `-9.950 kcal/mol` — un ecart
total de **0.105 kcal/mol**, soit le quart du bruit inter-conformations mesure
sur ce jeu. Celle-ci est a `-10.055`.

> Le criblage les separe de moins que son incertitude, et les trois ont la meme
> cible endocrinienne a 100 pM. Les departager n'a pas de sens ; les ecarter
> ensemble, si.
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
