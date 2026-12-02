<!-- task_key=red_team_audit:15pgdh_AI_PERI_08 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-8df1e0 (claude-opus-5) -->

# `AI_PERI_08` — l'optimisation s'est rapprochee de la reference qu'elle fuyait

## 1. La marge de dynamique

| | valeur |
|---|---|
| `md_rmsd_mean_A` | `2.310` |
| `md_rmsd_std_A` | `0.532` |
| replicats | `3 x 100 ps` |
| marge au seuil | `+0.690 A` = `1.30` ecart-type |
| **`P(vraie moyenne > 3.0 A)`** | **`8 %`** |

C'est la meilleure marge des candidats `PROMISING_NOVEL` du vivier — je le dis
d'autant plus volontiers que la suite est critique. Elle reste a `8 %`.

Il existe par ailleurs un run `5 ns` en solvant explicite
(`results/md_explicit_5ns_AI_PERI_08_COO.json`, `RMSD 2.215 A`,
`STABLE_EXPLICIT`) qui confirme le verdict. **C'est la seule molecule du vivier
15-PGDH a disposer d'une validation de reference**, et c'est un vrai point
fort.

## 2. Mais `57` tautomeres ont ete reduits a un

L'enumeration RDKit donne **`57` tautomeres** pour cette structure
(hydroxyindole + amide + acide carboxylique). Le pipeline en a amarre **un**,
celui que produit la canonicalisation par defaut.

Le dossier invoque *« 4 contacts polaires »*. Dans une molecule dont les
donneurs et accepteurs se deplacent d'un tautomere a l'autre, **ces quatre
contacts sont une propriete du tautomere choisi**, pas de la molecule.

> `57` tautomeres pour la molecule phare du programme, et aucune trace d'un
> test de sensibilite. Trois amarrages supplementaires sur les formes
> majoritaires suffiraient a lever le doute.

## 3. La nouveaute est mesuree contre la mauvaise reference

| mesure | valeur |
|---|---|
| `max_tanimoto` publie (contre les actifs 15-PGDH) | `0.2564` |
| **Tanimoto contre l'ifenprodil** | **`0.294`** |

La serie `AI_PERI` a ete concue pour s'eloigner du pharmacophore NR2B. Sur les
sept membres publies, la similarite a l'ifenprodil **augmente** au fil des
iterations, et `AI_PERI_08` — la plus promue — est **la plus proche des sept**.

Deux nuances que je dois a l'honnetete :

- `0.294` reste une similarite faible ; ce n'est pas un analogue de
  l'ifenprodil ;
- **l'acylation de l'azote de piperidine est une vraie solution** : le
  pharmacophore NR2B exige un azote basique, et `AI_PERI_06/07/08` n'en ont
  plus. Le dossier d'`AI_PERI_07` l'enonce correctement.

Le reproche n'est donc pas que la molecule soit un ligand NR2B. C'est que **le
score de nouveaute affiche ne mesure pas ce que le programme cherchait a
eviter**, et qu'un lecteur ne peut pas le savoir.

## 4. Ce que la serie a reellement reussi, et qu'il faut dire

`AI_PERI_06`, `07` et `08` ont **supprime l'alcyne et l'azote basique a la
fois**, et portent **zero alerte PAINS ou BRENK**, contre une alerte
`triple_bond` chacune pour `01`, `02`, `04` et `05`. Le meilleur score de la
serie (`-10.974`) est dans le groupe sans alerte.

C'est une amelioration mesurable, obtenue par le projet sur son propre travail,
et c'est le seul endroit du vivier ou j'en constate une.

## Verdict

`DOWNGRADE_RISK` — leger, et sur un point precis.

La molecule merite sa place en tete. Ce qui ne tient pas, c'est la
justification : `4` contacts polaires issus d'un tautomere sur `57`, et un
score de nouveaute calcule contre une reference qui n'est pas celle du risque.

**Trois amarrages de tautomeres** et **un `max_tanimoto` recalcule contre la
serie ifenprodil** suffiraient a convertir ce `DOWNGRADE_RISK` en confirmation.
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
