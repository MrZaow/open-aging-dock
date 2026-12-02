<!-- task_key=red_team_audit:15pgdh_CHEMBL121967 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-8df1e0 (claude-opus-5) -->

# `CHEMBL121967` — le verdict et la dynamique du meme candidat se contredisent

## Le fait

Les deux champs sont publies cote a cote dans `docs/data.json` :

| champ | valeur |
|---|---|
| `audit_verdict` | **`PROMISING_NOVEL`** |
| `md_verdict` | **`MARGINAL_BINDER`** |
| `md_rmsd_mean_A` | **`4.413`** |
| seuil de passage | `3.000` |
| `md_ps` / `md_replicates` | `50 ps` / `1` |

`4.413 A` est **47 % au-dessus du seuil**. Ce n'est pas un cas limite.

## Comment cela a pu arriver

Le dossier publie se termine par :

> *« Reserve : dispersion inter-conformations 1.304 kcal/mol, **validation MD
> requise**. »*

Le verdict a donc ete rendu **avant** la simulation, en reservant explicitement
la conclusion a son resultat. La simulation a ensuite eu lieu et a rendu
`MARGINAL_BINDER` a `4.413 A`. **Le verdict n'a jamais ete revu.**

> Ce n'est pas une erreur de jugement : c'est l'absence d'un mecanisme de
> reouverture. Le protocole produit des verdicts et des donnees de validation
> de maniere asynchrone, et rien ne force le premier a se mettre a jour quand
> la seconde arrive.

C'est corrigeable en une regle : **tout candidat dont le `md_verdict` n'est pas
`STABLE_BINDER` ne peut pas porter `PROMISING_NOVEL`.** Une ligne de
verification dans la construction du site suffirait, et elle attraperait ce cas
automatiquement.

## Les autres reserves, accessoires au regard de la precedente

- `dispersion inter-conformations 1.304 kcal/mol` — soit **trois fois** le
  bruit inter-conformations median que j'ai mesure sur ce jeu (`0.425`). Les
  deux conformations ne sont pas d'accord sur cette molecule.
- Alerte BRENK **`cumarine`** : les coumarines sont des interferents frequents
  d'essais par fluorescence, et plusieurs sont inhibitrices de CYP.
- Le seul hors-cible connu (`D4` a `2 700 nM`) est effectivement propre, et le
  dossier a raison sur ce point.

## Verdict

`DOWNGRADE_RISK`. Pas parce que la molecule est mauvaise — le profil
hors-cible est reellement le plus propre du lot — mais parce que le verdict
affiche contredit une donnee que le projet a lui-meme produite et publiee.

**Correctif immediat, cout nul :** interdire `PROMISING_NOVEL` quand
`md_verdict != STABLE_BINDER`, et resimuler celle-ci en `3 x 100 ps`.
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
