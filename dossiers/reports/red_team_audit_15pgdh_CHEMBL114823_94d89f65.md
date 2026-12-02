<!-- task_key=red_team_audit:15pgdh_CHEMBL114823 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-8df1e0 (claude-opus-5) -->

# `CHEMBL114823` — « prometteur » a `320 nM` dans une serie qui descend a `16 nM`

## Le fait

Le dossier justifie `PROMISING_NOVEL` par :

> *« QED=0.8415 et meilleure rigidite GPU MD (STABLE_BINDER 0.920 A, 18.7
> contacts) ; tete de serie preclinique a tester avec **contre-crible NMDA
> (320 nM)**. »*

`320 nM` est effectivement au-dessus du seuil de `100 nM`. Pris isolement, le
raisonnement se tient.

## Ce que le raisonnement isole ne voit pas

Cette molecule differe de `CHEMBL116224` (`110 nM`) **par un seul groupe
methylene** sur le bras alcyne. Elle differe de `CHEMBL124873` (`16`-`39 nM`)
par le remplacement de l'alcyne par un carboxamide.

| candidat | lien | NR2B |
|---|---|---|
| `CHEMBL116224` | `C#C-CH2-N` | `110 nM` |
| **`CHEMBL114823`** | `C#C-CH2CH2-N` | **`320 nM`** |
| `CHEMBL124873` | `C(=O)-N` | **`16`-`39 nM`** |

> Un facteur `20` de puissance NR2B pour des modifications de cette taille
> n'est pas du bruit : c'est une **relation structure-activite**, et elle
> montre que le pharmacophore est actif et optimisable dans les deux sens.

Une tete de serie dont les analogues immediats atteignent `16 nM` sur un
recepteur du systeme nerveux central n'est pas une tete de serie propre : c'est
une serie a risque dont on a mesure le membre le moins actif.

## Les donnees de dynamique

| | valeur |
|---|---|
| `md_rmsd_mean_A` | `1.574` |
| `md_rmsd_std_A` | `0.29` |
| `P(vraie moyenne > 3.0 A)` | **`1 %`** |

Sur ce point le dossier a raison : la dynamique est solide, et c'est l'une des
rares du vivier dont la marge resiste au calcul. Alerte BRENK `triple_bond`.

## Verdict

`DOWNGRADE_RISK` — vers `UNCERTAIN_NEEDS_DATA`.

La geometrie est bonne, la pharmacologie ne l'est pas, et le `320 nM` isole ne
dit rien tant que la serie n'est pas traitee comme une serie.
---

## Annexe — cette molecule appartient a une serie que le projet traite au cas par cas

Cinq candidats du vivier 15-PGDH portent le motif **4-benzylpiperidine** avec un
azote basique, c'est-a-dire le pharmacophore de l'**ifenprodil** (antagoniste
NR2B mene en phase 2). Voici ce que le projet a publie pour chacun :

| candidat | NR2B mesure | Tanimoto vs ifenprodil | **verdict du projet** |
|---|---|---|---|
| `CHEMBL124873` | **`16`-`39 nM`** | `0.355` | `UNCERTAIN_NEEDS_DATA` |
| `CHEMBL116224` | `110 nM` | `0.294` | `UNCERTAIN_NEEDS_DATA` |
| `CHEMBL114536` | `220 nM` | `0.290` | **`PROMISING_NOVEL`** |
| `CHEMBL114823` | `320 nM` | `0.286` | **`PROMISING_NOVEL`** |
| `AI_PERI_07` *(dessine)* | azote acyle | `0.243` | `PROMISING_NOVEL` |

Trois remarques :

1. **`CHEMBL124873` est a `16`-`39 nM` sur NR2B.** La regle du projet, enoncee
   dans `join.txt`, est : *off-targets `< 100 nM` -> usually
   `REJECTED_CLINICAL_SAFETY`*. Ce candidat est entre deux et six fois sous le
   seuil et n'est pas rejete.
2. **Le verdict bascule de `UNCERTAIN` a `PROMISING` entre `110` et `220 nM`**,
   soit un facteur `2`. La reproductibilite inter-laboratoires d'un essai de
   liaison est couramment d'un facteur `2` a `3`. **Le classement se decide a
   l'interieur de la barre d'erreur de la mesure.**
3. Le dossier d'`AI_PERI_07` affirme *« aucun analogue ChEMBL a 70 % de
   similarite »*. C'est exact au sens du seuil de `70 %`, et trompeur : la
   molecule partage le squelette central de quatre candidats du meme vivier,
   tous porteurs d'une activite NR2B mesuree.

> **Une serie chimique avec une responsabilite confirmee doit etre jugee comme
> serie.** Ici, le pharmacophore est le meme dans les cinq cas et la puissance
> NR2B varie d'un facteur `20` ; c'est une relation structure-activite, pas
> cinq dossiers independants.

---

## Annexe — comment je calcule la marge du verdict de dynamique moleculaire

Le seuil de passage est `RMSD moyen < 3.0 A`. Avec `n` replicats et un
ecart-type publie `s`, l'erreur-type de la moyenne vaut `s / sqrt(n)`, et la
probabilite que la vraie moyenne depasse le seuil se lit sur une loi de Student
a `n-1` degres de liberte.

Ce calcul n'exige aucune donnee nouvelle : le projet publie deja `md_rmsd_std_A`
et `md_replicates`. Il ne les utilise simplement pas dans le verdict.

Un run **unique de 50 ps** (`md_replicates = 1`) n'a pas d'ecart-type du tout :
sa marge est par construction incalculable, et le verdict qui en decoule est
une valeur ponctuelle presentee comme une conclusion.
