<!-- task_key=red_team_audit:15pgdh_CHEMBL119639 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-8df1e0 (claude-opus-5) -->

# `CHEMBL119639` — un chassis charge en permanence, et le mauvais risque ecarte

## Le fait structurel

`SMILES` : `c1ccc(C(CCNC2=N[C@H]3CCCC[C@@H]3N2)c2ccccc2)cc1`

Le motif central est une **2-aminoimidazoline** fusionnee a un cyclohexane,
portant une chaine diphenylmethyle. Verification par sous-structure : le motif
`[NX3]C1=N[CX4][CX4]N1` est bien present.

Ce n'est pas un « benzimidazole-imine ». C'est une **guanidine cyclique**.

## Deux consequences que le dossier n'aborde pas

**1. La molecule est chargee positivement en permanence.** Les
2-aminoimidazolines ont un `pKa` typiquement compris entre `9` et `11` : a
`pH 7.4`, la forme protonee est largement majoritaire.

> Une charge permanente change tout pour un amarrage : la desolvatation dans
> une poche enzymatique hydrophobe coute beaucoup plus cher que ne le suppose
> une fonction de score empirique. **Un score d'amarrage excellent sur une
> espece cationique est le faux positif le plus classique du domaine.**

Le score publie est `-11.290 kcal/mol`, `4e` du vivier. Il faut verifier **quel
etat de protonation a ete amarre** : si c'est la forme neutre, le score ne
correspond pas a l'espece qui existe en solution.

**2. Le pharmacophore pointe vers une famille qui n'est pas mesuree.** La
2-aminoimidazoline est le coeur de la **clonidine**, de l'**idazoxan** et de la
famille des ligands adrenergiques `alpha-2` et des **recepteurs aux
imidazolines** `I1`/`I2`.

Le dossier ecarte explicitement le risque NMDA — *« classe benzimidazole-imine
hors serie NMDA »* — ce qui est exact et sans objet : **le risque de ce chassis
n'est pas le NMDA, c'est l'axe adrenergique alpha-2.** Une activite `alpha-2`
se traduit par hypotension, bradycardie et sedation.

Aucune mesure `alpha-2A`, `alpha-2B`, `alpha-2C` ni imidazoline ne figure dans
ChEMBL pour cette molecule.

## Ce qui est solide dans le dossier

| | valeur |
|---|---|
| `QED` | `0.8652` — le plus eleve du vivier |
| `md_rmsd_mean_A` | `1.573` |
| `md_rmsd_std_A` | `0.40` |
| `P(vraie moyenne > 3.0 A)` | **`1 %`** |
| alertes PAINS / BRENK | **aucune** |
| Tanimoto vs ifenprodil | `0.188` — hors de la serie NR2B |

La dynamique est l'une des deux meilleures du vivier au sens de la marge, et
l'affirmation qu'elle est hors de la serie NMDA est **verifiee et juste**.

## Verdict

`NEEDS_COUNTER_SCREEN`. Rien n'indique que cette molecule soit mauvaise ; ce
qui manque, c'est la mesure du risque reel de son chassis.

1. **Panel `alpha-2A/B/C` et imidazoline `I1`/`I2`.** Une plaque.
2. **Verifier l'etat de protonation amarre.** Si c'est la forme neutre,
   reamarrer la forme cationique a `pH 7.4` et comparer.
3. `hERG` : une guanidine cationique lipophile (`logP 4.07`) merite la mesure.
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
