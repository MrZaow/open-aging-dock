## Une flavanone prenylee — active, cytotoxique, et sans aucune mesure en nM

La structure est une **flavanone portant un prenyle et un noyau
2,2-dimethylchromene**, avec phenol libre. C'est un produit naturel vegetal.

ChEMBL contient 10 mesures. **Aucune n'est en nanomolaires :**

| mesure | valeur | unite |
|---|---|---|
| IC50 | **0.7** | **ug/mL** |
| CC50 (cytotoxicite) | **16.8** | **ug/mL** |
| Inhibition | 48.3 / 54.1 / 62.2 / 78.1 | **%** |
| No. of pits | 74 / 68 | *(sans unite)* |

### Trois raisons de ne pas conclure

**1. L'index de selectivite est de 24.** `16.8 / 0.7`. Pour un produit naturel,
c'est etroit : l'activite et la toxicite sont separees d'un facteur inferieur a
deux ordres de grandeur.

**2. Le chimiotype est un interferent connu.** Les flavonoides prenyles
combinent phenol libre, systeme conjugue et forte lipophilie (`logP 5.79`,
violation de Lipinski) — la signature des composes qui repondent positivement
dans de nombreux essais sans mecanisme defini. Alerte BRENK `isolated_alkene`
sur le prenyle.

**3. Le contre-criblage n'a rien vu**, parce que le filtre ne lit que les
mesures en `nM`. Une molecule avec dix mesures, dont une cytotoxicite, est
rendue comme n'ayant aucune cible connue.

### Ce qu'il faudrait

Une conversion molaire des deux valeurs `ug/mL` (triviale : MW 390) et un
contre-essai d'interference (agregation, fluorescence, redox).
### Reserve commune a tout ce lot

Aucune des 40 molecules de cette vague n'a de verdict de dynamique
moleculaire : `md_verdict` est nul pour toutes. L'evaluation repose
entierement sur le score d'amarrage.

Sur ce jeu, l'ecart entre les deux conformations vaut en mediane
0.425 kcal/mol, et les 40 candidats s'etalent sur 1.30 kcal/mol au total.
L'ordre a l'interieur du lot n'est pas resolu.
