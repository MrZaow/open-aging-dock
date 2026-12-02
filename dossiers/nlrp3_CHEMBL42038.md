## Un analogue de camptothecine — cytotoxique sur toutes les lignees testees

La structure porte le systeme pentacyclique de la **camptothecine** :
quinoline fusionnee, pyrrolo-quinolinone, et surtout la **lactone alpha-hydroxy
a six chainons du cycle E**, qui est le pharmacophore des poisons de la
topoisomerase I (topotecane, irinotecane).

ChEMBL contient 7 mesures. Toutes sont des `GI50` sur le panel NCI :

| lignee | tissu | GI50 |
|---|---|---|
| ACHN | rein | **210 nM** |
| HOP-62 | poumon | **290 nM** |
| UACC-62 | melanome | **410 nM** |
| DU-145 | prostate | **450 nM** |
| OVCAR-8 | ovaire | **760 nM** |
| NCI/ADR-RES | sein, multiresistante | **790 nM** |
| SF-268 | SNC | (sans valeur) |

### Pourquoi c'est un rejet

Une inhibition de croissance entre 210 et 790 nM sur **six tissus differents**
n'est pas une selectivite : c'est une cytotoxicite generale. Le fait que la
lignee **multiresistante** NCI/ADR-RES soit touchee a 790 nM confirme que le
mecanisme n'est pas contourne par les pompes d'efflux — comportement attendu
d'un poison de la topoisomerase I.

### Le point methodologique, et il est important

> **Le contre-criblage du projet rend « aucune cible connue » pour cette
> molecule.** Les sept mesures existent, elles sont dans ChEMBL, et elles sont
> sub-micromolaires. Elles sont invisibles parce que leur `standard_type` est
> `GI50`, et que le filtre ne regarde que `IC50`, `Ki`, `Kd` et `EC50`.

Une molecule qui tue toutes les lignees a 210 nM est declaree propre pour une
raison de vocabulaire.
### Reserve commune a tout ce lot

Aucune des 40 molecules de cette vague n'a de verdict de dynamique
moleculaire : `md_verdict` est nul pour toutes. L'evaluation repose
entierement sur le score d'amarrage.

Sur ce jeu, l'ecart entre les deux conformations vaut en mediane
0.425 kcal/mol, et les 40 candidats s'etalent sur 1.30 kcal/mol au total.
L'ordre a l'interieur du lot n'est pas resolu.
