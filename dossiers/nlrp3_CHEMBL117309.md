## Un chimiotype de kinase avec une seule mesure faible

| cible | valeur |
|---|---|
| Tyrosine-protein kinase Lck | 11 000 nM |

11 micromolaires n'est pas une responsabilite. Je ne rejette pas.

### Mais la structure demande davantage

Le squelette est une **2-aminobenzimidazole fusionnee a une quinazoline-dione**,
portant une **aniline 2,6-difluoree**. C'est un motif de **charniere de kinase**
canonique : donneur et accepteur de liaison hydrogene aux bonnes distances.

Une molecule construite sur ce motif qui ne donne que 11 uM sur Lck n'est pas
necessairement selective — elle est surtout **peu testee**. Une seule mesure
dans ChEMBL, **zero article PubMed**.

Alerte BRENK `phthalimide` sur le systeme imide, partagee avec la sotrastaurine
du meme lot — qui, elle, touche 370 cibles.

### Ce qu'il faudrait

Un panel de kinases. C'est un essai commercial standard, et c'est la seule
facon de distinguer « selectif » de « jamais regarde ».
### Reserve commune a tout ce lot

Aucune des 40 molecules de cette vague n'a de verdict de dynamique
moleculaire : `md_verdict` est nul pour toutes. L'evaluation repose
entierement sur le score d'amarrage.

Sur ce jeu, l'ecart entre les deux conformations vaut en mediane
0.425 kcal/mol, et les 40 candidats s'etalent sur 1.30 kcal/mol au total.
L'ordre a l'interieur du lot n'est pas resolu.
