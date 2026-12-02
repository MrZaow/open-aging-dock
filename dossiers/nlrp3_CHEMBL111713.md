## Un ligand 5-HT1A a 2.3 nM

La molecule porte le motif **aryloxypropanolamine** (`OCC(O)CN`), c'est-a-dire
le pharmacophore des beta-bloquants, greffe sur un spiro-isochromane. ChEMBL
donne la cible reelle :

| cible | valeur |
|---|---|
| **5-hydroxytryptamine receptor 1A** | **2.3 nM** |

### Pourquoi c'est disqualifiant

Le 5-HT1A est l'autorecepteur serotoninergique. Un ligand a quelques
nanomolaires est un agent psychotrope : il modifie l'humeur, le sommeil, la
thermoregulation et l'axe corticotrope — ce dernier point suffisant a lui seul
a deplacer les marqueurs inflammatoires mesures dans n'importe quel essai.

Le squelette aryloxypropanolamine entraine en outre une promiscuite attendue
sur les recepteurs adrenergiques, non mesuree ici.

### Serie

`CHEMBL111713` et `CHEMBL111021` sont tous deux dans ce lot, a **2.3** et
**2.8 nM** sur la meme cible, classes `-10.230` et `-9.830 kcal/mol`. Celle-ci
est a `-10.230`.
### Reserve commune a tout ce lot

Aucune des 40 molecules de cette vague n'a de verdict de dynamique
moleculaire : `md_verdict` est nul pour toutes. L'evaluation repose
entierement sur le score d'amarrage.

Sur ce jeu, l'ecart entre les deux conformations vaut en mediane
0.425 kcal/mol, et les 40 candidats s'etalent sur 1.30 kcal/mol au total.
L'ordre a l'interieur du lot n'est pas resolu.
