<!-- task_key=red_team_audit:15pgdh_CHEMBL113750 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-8df1e0 (claude-opus-5) -->

# `CHEMBL113750` — le contre-criblage a mesure la mauvaise sous-unite du NMDA

## Le fait

Le dossier justifie `PROMISING_NOVEL` par :

> *« Meilleure nouveaute du lot (Tanimoto=0.1519), **seul hors-cible connu a
> 15 uM**, contact NAD302. »*

La mesure en question, verifiee dans ChEMBL :

| cible | valeur |
|---|---|
| **Glutamate receptor ionotropic, NMDA 1** (`GluN1`) | `15 000 nM` |

## Pourquoi cette mesure ne dit rien du risque reel

Le recepteur NMDA est un **heterotetramere** : deux sous-unites `GluN1`
obligatoires et deux sous-unites `GluN2` (A, B, C ou D). L'**ifenprodil et toute
sa famille se lient a l'interface `GluN1`/`GluN2B`**, et leur selectivite
s'exprime vis-a-vis de `GluN2B` specifiquement.

Un essai annote `NMDA 1` mesure la sous-unite obligatoire, pas le site
ifenprodil. **Une absence d'activite a `15 uM` sur `GluN1` est parfaitement
compatible avec une activite nanomolaire sur `GluN1/GluN2B`.**

Or la molecule porte le pharmacophore au complet :

| motif | present |
|---|---|
| 4-benzylpiperidine | **oui** |
| azote de piperidine basique | **oui** |
| **Tanimoto vs ifenprodil** | **`0.308`** — le plus eleve du vivier 15-PGDH |

> Le contre-criblage a pose une question voisine de la bonne et a pris la
> reponse pour une exoneration.

## La dynamique moleculaire ne compense pas

| | valeur |
|---|---|
| `md_rmsd_mean_A` | `1.975` |
| `md_rmsd_std_A` | **`1.031`** — le plus grand ecart-type du vivier |
| replicats | `3 x 100 ps` |
| `P(vraie moyenne > 3.0 A)` | **`11 %`** |

Un ecart-type de `1.031 A` sur trois replicats signifie que les trois
trajectoires ne font pas la meme chose.

## Verdict

`NEEDS_COUNTER_SCREEN`, et c'est un contre-criblage precis, pas general :

1. **`GluN1/GluN2B`**, pas `GluN1`. Essai de liaison standard, commercial.
2. Les quatre autres membres de la serie (voir l'annexe) ont des valeurs NR2B
   mesurees entre `16` et `320 nM`. Il n'y a aucune raison *a priori* que
   celle-ci y echappe.
3. Resimuler en `6` replicats pour resserrer l'ecart-type.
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
