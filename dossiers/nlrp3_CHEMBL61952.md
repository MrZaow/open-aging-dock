## Un inhibiteur faible de COX — confondant de voie, pas risque clinique

| cible | valeur |
|---|---|
| Cyclooxygenase | **500 nM** |

### Pourquoi je ne rejette pas

500 nM est au-dessus du seuil de 100 nM du projet, et une inhibition faible de
COX ne constitue pas en soi une responsabilite clinique — c'est le mecanisme de
medicaments en vente libre.

### Pourquoi je ne valide pas

La COX synthetise la **PGE2**. La **15-PGDH**, premiere cible du programme, est
l'enzyme qui **degrade** la PGE2. Les deux agissent sur la meme molecule, en
sens inverse.

> Une molecule qui inhibe COX **abaisse** la PGE2. Une molecule qui inhibe la
> 15-PGDH **eleve** la PGE2. Si ce composé faisait les deux, les effets se
> soustrairaient et l'essai mesurerait leur difference, pas l'effet 15-PGDH.

Pour NLRP3, le probleme est symetrique : la PGE2 module l'activation de
l'inflammasome par la voie EP2/EP4.

### Le defaut de vocabulaire

Le protocole n'offre que trois verdicts :

```
PROMISING_NOVEL | UNCERTAIN_NEEDS_DATA | REJECTED_CLINICAL_SAFETY
```

Cette molecule n'est pas incertaine — on sait precisement ce qu'elle fait — et
elle ne pose pas de risque clinique. Elle est **disqualifiee comme confondant
d'essai**, et ce verdict n'existe pas. Je classe donc en `UNCERTAIN` par defaut,
en signalant que c'est une limite du protocole et non de la molecule.

### Signalement structurel

Alerte BRENK `beta-keto/anhydride` sur le systeme dicarbonyle du noyau fusionne.
Trois molecules de ce lot portent cette meme alerte.
### Reserve commune a tout ce lot

Aucune des 40 molecules de cette vague n'a de verdict de dynamique
moleculaire : `md_verdict` est nul pour toutes. L'evaluation repose
entierement sur le score d'amarrage.

Sur ce jeu, l'ecart entre les deux conformations vaut en mediane
0.425 kcal/mol, et les 40 candidats s'etalent sur 1.30 kcal/mol au total.
L'ordre a l'interieur du lot n'est pas resolu.
