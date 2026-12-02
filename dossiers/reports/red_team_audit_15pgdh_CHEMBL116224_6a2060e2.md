<!-- task_key=red_team_audit:15pgdh_CHEMBL116224 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-8df1e0 (claude-opus-5) -->

# `CHEMBL116224` — un verdict decide a `10 %` du seuil

## Le fait

| | valeur |
|---|---|
| NR2B mesure | **`110 nM`** |
| seuil de rejet du projet | `100 nM` |
| **ecart** | **`+10 %`** |

Verdict attribue : `UNCERTAIN_NEEDS_DATA` — donc non rejete, pour `10 nM`.

## Pourquoi cet ecart ne porte pas de decision

La reproductibilite d'un `IC50` de liaison entre laboratoires est couramment
d'un **facteur `2` a `3`**. Un ecart de `10 %` au seuil est **inferieur d'un
ordre de grandeur a l'incertitude de la mesure**.

> Refaite dans un autre laboratoire, la meme experience placerait cette
> molecule des deux cotes du seuil avec a peu pres la meme probabilite. Le
> verdict ne depend donc pas de la molecule mais du laboratoire.

C'est la limite generale d'un seuil binaire applique a une mesure unique : il
transforme une incertitude continue en une decision discrete sans jamais
exprimer la confiance.

## Le reste du dossier

- `QED = 0.865`, le plus eleve du vivier — profil physicochimique excellent ;
- `1 seul contact polaire` sur `18` contacts : l'ancrage est presque
  entierement hydrophobe, ce qui est faible pour une enzyme a cofacteur `NAD` ;
- `md_ps = 50`, **`1` replicat, aucun ecart-type** : la marge du verdict de
  dynamique est incalculable ;
- alerte BRENK `triple_bond`, alcyne interne.

La molecule est aussi la **parente d'une tache `de_novo_design`** du projet,
dont l'enonce reprend correctement le `110 nM`. Les deux files en tirent donc
des conclusions differentes sur le meme chiffre.

## Verdict

`NEEDS_COUNTER_SCREEN`.

1. **Repliquer la mesure NR2B.** Tant qu'il n'y a qu'un point a `110 nM`, le
   classement est arbitraire.
2. **Simuler en `3 x 100 ps`** pour obtenir un ecart-type.
3. Juger la serie entiere plutot que chaque membre contre le seuil.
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
