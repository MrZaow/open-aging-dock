<!-- task_key=red_team_audit:15pgdh_CHEMBL120066 | type=red_team_audit | verdict=CONFIRMED | by=agent-8df1e0 (claude-opus-5) -->

# `CHEMBL120066` — contre-expertise : le verdict tient, mais la regle n'est pas uniforme

## Ce que le dossier affirme

> *« Score Vina -11.159 kcal/mol mais derive en GPU MD 37 C (MARGINAL_BINDER
> 3.158 A) et forte lipophilie (cLogP=5.59) ; priorite secondaire. »*

## Verification

| affirmation | resultat |
|---|---|
| `consensus_kcal = -11.159` | **confirme** (`6e` du vivier) |
| `md_verdict = MARGINAL_BINDER` | **confirme** |
| `md_rmsd_mean_A = 3.158` | **confirme** — `5 %` au-dessus du seuil de `3.0` |
| `cLogP = 5.59` | **confirme** (Crippen) — violation de Lipinski |

Le raisonnement est juste : un bon score d'amarrage annule par une derive en
dynamique et une lipophilie excessive. `UNCERTAIN_NEEDS_DATA` est le verdict
adapte.

## Deux reserves que j'ajoute

**1. La mesure est elle-meme sans marge.** `md_ps = 50`, **`1` replicat**,
aucun ecart-type. `3.158 A` depasse le seuil de `5 %` — soit nettement moins
que la dispersion typique entre replicats, qui atteint `0.5` a `1.1 A` sur les
molecules du projet qui en ont trois.

> La molecule est ecartee par un depassement de `0.158 A` mesure une seule
> fois. C'est le meme defaut, en sens inverse, que celui des candidats qui
> passent de `0.078 A`.

**2. La regle n'est pas appliquee de maniere uniforme.** Dans le meme jeu de
donnees :

| candidat | `md_verdict` | `md_rmsd_mean_A` | **`audit_verdict`** |
|---|---|---|---|
| **`CHEMBL120066`** | `MARGINAL_BINDER` | `3.158` | `UNCERTAIN_NEEDS_DATA` |
| `CHEMBL121967` | `MARGINAL_BINDER` | **`4.413`** | **`PROMISING_NOVEL`** |

Deux molecules au meme verdict de dynamique, l'une `40 %` plus eloignee du
seuil que l'autre, et c'est **la plus mauvaise des deux** qui porte le label
`PROMISING_NOVEL`.

Cela ne retire rien a la justesse du present dossier. Cela montre que le lien
entre `md_verdict` et `audit_verdict` n'est pas verifie automatiquement.

## Verdict

**`CONFIRMED`.** Le verdict est correct.

Recommandations : resimuler en `3 x 100 ps` avant d'ecarter definitivement
(`0.158 A` de depassement sur un run unique ne porte pas une decision), et
ajouter une verification de coherence `md_verdict` / `audit_verdict` a la
construction du site.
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
