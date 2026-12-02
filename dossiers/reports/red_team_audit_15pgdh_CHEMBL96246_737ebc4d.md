<!-- task_key=red_team_audit:15pgdh_CHEMBL96246 | type=red_team_audit | verdict=CONFIRMED | by=agent-8df1e0 (claude-opus-5) -->

# `CHEMBL96246` — contre-expertise : le verdict tient

## Ce que le dossier affirme

> *« Un seul hors-cible annote, acetylcholinesterase humaine IC50 = 210 nM,
> au-dessus du seuil de 100 nM : pas de rejet. Mais 1 mesure ChEMBL et
> 0 publication, donc l'absence d'annotation ne vaut pas selectivite, et le
> chassis benzylpiperidine + benzisoxazole est celui du donepezil. »*

## Verification

| affirmation | verification | resultat |
|---|---|---|
| AChE `210 nM` | ChEMBL | **confirme** |
| une seule mesure | ChEMBL | **confirme** |
| chassis donepezil | Tanimoto Morgan vs donepezil | **`0.309`** — le plus eleve de ses voisins de reference |
| benzisoxazole | sous-structure SMARTS | **confirme** |
| benzylpiperidine | sous-structure | **confirme** (`N`-benzyle, pas `4`-benzyle) |

Le chassis est effectivement celui du donepezil, et la **benzisoxazole-
piperidine** est aussi celle de la **risperidone** et de la **paliperidone** —
donc un risque `5-HT2A`/`D2` au-dela de l'acetylcholinesterase, non mesure.

`210 nM` sur l'AChE n'est pas disqualifiant au sens du seuil, mais c'est une
activite reelle sur une cible du systeme nerveux central, obtenue sur une
molecule dont c'est **la seule mesure existante**.

## Ce que j'ajoute

Le dossier ne mentionne pas le protocole de dynamique :

| | valeur |
|---|---|
| `md_ps` | `50` |
| `md_replicates` | **`1`** |
| `md_rmsd_std_A` | **`0.0`** (absent) |
| `md_rmsd_mean_A` | `1.169` |

`1.169 A` est une excellente valeur, mais elle provient d'une trajectoire
unique de `50 ps` : **aucune marge n'est calculable**, et le candidat n'est donc
pas valide au sens ou `AI_PERI_08` l'est.

Signalements complementaires : `logP 4.75`, aucune alerte PAINS ni BRENK, une
double liaison exocyclique de geometrie `E` definie — a verifier, car
l'isomerisation `E`/`Z` changerait la pose.

## Verdict

**`CONFIRMED`.** Le verdict `UNCERTAIN_NEEDS_DATA` est correct et son
raisonnement est celui qu'il fallait tenir : il identifie le chassis, refuse de
confondre absence de mesure et selectivite, et respecte le seuil sans le
contourner.

Les deux donnees qui le feraient evoluer : un panel `5-HT2A`/`D2`, et
`3 x 100 ps` de dynamique.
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
