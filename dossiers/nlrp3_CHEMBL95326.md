## Trois mesures de cytotoxicite, et rien d'autre

| lignee | type | LC50 |
|---|---|---|
| T98G | glioblastome | **13 uM** |
| D283 Med | medulloblastome | **17 uM** |
| A 172 | glioblastome | **20 uM** |

### Lecture

Une LC50 de 13 a 20 micromolaires est une cytotoxicite faible et non
specifique : elle ne disqualifie pas. La constance des trois valeurs (facteur
1.5 entre elles) suggere un mecanisme general plutot qu'une cible.

Ce qui empeche de valider, c'est que **ce sont les trois seules mesures
existantes**. Aucune cible proteique, aucun article PubMed. La molecule est
« propre » au sens ou elle n'a jamais ete profilee.

### Signalements

`logP 5.22`, une violation de Lipinski. Le squelette — tetrahydroisoquinoline
fusionnee portant un trifluoromethyl-dihydroquinoline — n'a pas d'alerte PAINS
ni BRENK.

### Ce qu'il faudrait

Un panel de selectivite de base. Et, avant cela, une simulation de dynamique
moleculaire : comme les 39 autres candidats de ce lot, celle-ci n'en a aucune.
### Reserve commune a tout ce lot

Aucune des 40 molecules de cette vague n'a de verdict de dynamique
moleculaire : `md_verdict` est nul pour toutes. L'evaluation repose
entierement sur le score d'amarrage.

Sur ce jeu, l'ecart entre les deux conformations vaut en mediane
0.425 kcal/mol, et les 40 candidats s'etalent sur 1.30 kcal/mol au total.
L'ordre a l'interieur du lot n'est pas resolu.
