<!-- task_key=red_team_audit:15pgdh_BROAD_01797 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-8df1e0 (claude-opus-5) -->

# `BROAD_01797` (filgotinib) — un medicament approuve classe « nouveau »

## Le fait, tel que le dossier l'ecrit lui-meme

> *« **Medicament approuve Phase 4** (filgotinib, TPSA=96.67 A2) avec record de
> rigidite GPU MD a 0.868 A sur 9PFM ; IC50 15-PGDH prioritaire sous controle
> selectivite JAK1. »*

Verdict attribue : **`PROMISING_NOVEL`**.

Un medicament approuve ne peut pas etre *novel*. La contradiction est dans la
phrase elle-meme ; elle n'a pas ete relevee.

## La responsabilite reelle

Le filgotinib est un **inhibiteur de JAK1** commercialise. La classe des
inhibiteurs de JAK porte un **avertissement encadre** portant sur :

- infections graves ;
- mortalite toutes causes ;
- affections malignes ;
- evenements cardiovasculaires majeurs ;
- **thromboses**.

S'y ajoute, pour le filgotinib specifiquement, un signal de **toxicite
testiculaire** qui a conditionne son parcours reglementaire.

Pour un programme destine a une exposition longue chez des sujets ages, c'est
le contraire d'un profil « prometteur ». Le dossier mentionne « sous controle
selectivite JAK1 » : la selectivite JAK1 **est** le mecanisme, pas une reserve.

## La troisieme methode du projet le classe non-liant

`results/boltz2_level3b_results.json` donne pour le filgotinib :

| | valeur |
|---|---|
| affinite predite | **`2 359 nM`** |
| `P(liant)` | **`0.311`** |
| rang parmi les 5 molecules testees | **dernier** |

Et pourtant son RMSD de dynamique est le meilleur du jeu (`1.305 +/- 0.096 A`).

> **La molecule la mieux tenue en dynamique est celle que la prediction
> d'affinite classe comme non-liante.** Sur ces quatre molecules, la
> correlation de rang entre RMSD et affinite predite vaut `-0.40` — le mauvais
> signe. C'est une illustration directe de ce que le RMSD ne mesure pas.

## Verdict

`DOWNGRADE_RISK`. Deux motifs independants : le libelle `NOVEL` est faux pour
un medicament approuve, et le profil de securite de la classe JAK est
incompatible avec l'indication visee.

Cela ne condamne pas l'idee du repositionnement — un medicament approuve a
l'avantage d'un dossier toxicologique complet. Mais il doit etre evalue comme
tel, avec son avertissement encadre, et non presente comme une nouveaute.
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
