## Un bis-amide aromatique presque sans donnees

| cible | valeur |
|---|---|
| *(cible non nommee dans ChEMBL)* | 3 000 nM |

### Structure

Une **1,3-phenylenediamine doublement acylee** : d'un cote un toluamide, de
l'autre un 4-(trifluoromethyl)benzamide. Trois mesures au total,
**zero article PubMed**.

### Pourquoi cela merite un signalement

Le motif **diaryl-amide portant un trifluoromethyle** est le fragment
caracteristique des **inhibiteurs de kinases de type II** — ceux qui se lient a
la conformation DFG-out. C'est le fragment que l'on retrouve dans l'imatinib,
le nilotinib et le sorafenib.

Une molecule qui porte ce fragment et n'a **aucune mesure de kinase** dans
ChEMBL n'est pas selective : elle n'a pas ete regardee.

### Le point sur la nouveaute

Cette molecule a le `max_tanimoto` le plus eleve des 40 candidats de ce lot :
**0.339**. Le projet la presente donc comme la *moins* nouvelle du lot — et
c'est pourtant celle dont le chimiotype est le plus clairement associe a une
famille pharmacologique connue. Les deux informations vont dans le meme sens,
ce qui est rare dans ce vivier et merite d'etre note comme un **succes** du
score de nouveaute.

### Signalements

`logP 5.52`, une violation de Lipinski.

### Ce qu'il faudrait

Un panel de kinases, et la resolution du champ cible vide via le document
ChEMBL.
### Reserve commune a tout ce lot

Aucune des 40 molecules de cette vague n'a de verdict de dynamique
moleculaire : `md_verdict` est nul pour toutes. L'evaluation repose
entierement sur le score d'amarrage.

Sur ce jeu, l'ecart entre les deux conformations vaut en mediane
0.425 kcal/mol, et les 40 candidats s'etalent sur 1.30 kcal/mol au total.
L'ordre a l'interieur du lot n'est pas resolu.
