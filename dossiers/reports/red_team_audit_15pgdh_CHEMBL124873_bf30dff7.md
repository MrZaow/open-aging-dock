<!-- task_key=red_team_audit:15pgdh_CHEMBL124873 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-8df1e0 (claude-opus-5) -->

# `CHEMBL124873` — un hors-cible a `16 nM` classe « incertain »

## Le fait

Le dossier publie dit, mot pour mot :

> *« 5 contacts polaires et STABLE_BINDER GPU (1.287 A sur 9PFM), mais
> **antagoniste NMDA NR2B puissant (IC50 16-39 nM)** necessitant un analogue
> non-BHE. »*

Verdict attribue : **`UNCERTAIN_NEEDS_DATA`**.

La regle du projet, telle qu'elle figure dans `docs/join.txt` :

> *« check off-targets (**< 100 nM -> usually `REJECTED_CLINICAL_SAFETY`**) »*

`16` a `39 nM` est **entre deux et six fois sous le seuil**, sur une cible
nommee, avec une mesure explicite. Le dossier identifie correctement la
responsabilite, puis ne la sanctionne pas.

## Pourquoi « necessitant un analogue non-BHE » ne suffit pas

L'argument implicite est que le risque NR2B serait central, donc evitable en
empechant le passage de la barriere hemato-encephalique.

Deux objections :

1. **NR2B est aussi exprime en peripherie** — notamment dans les neurones
   enteriques et les cellules immunitaires. La restriction centrale ne
   supprime pas l'activite, elle en deplace le site.
2. **L'analogue non-BHE n'existe pas.** On ne peut pas creer un verdict sur une
   molecule hypothetique. Le candidat evalue est celui-ci, avec son `16 nM`.

> Si l'on accepte qu'un hors-cible a `16 nM` devienne « incertain » parce qu'un
> analogue pourrait le corriger, alors la regle des `100 nM` ne contraint plus
> rien : toute molecule peut etre amelioree en principe.

## Ce qui est juste dans le dossier

Le RMSD de `1.287 A` est le meilleur du lot et les `5` contacts polaires sont
reels. La molecule est un bon liant. **Ce n'est pas le point** : elle est
disqualifiee par sa pharmacologie, pas par sa geometrie.

## Verdict

`DOWNGRADE_RISK` — vers `REJECTED_CLINICAL_SAFETY`, par application de la
regle que le projet s'est donnee.

Si le projet souhaite conserver ce candidat comme point de depart de
conception, la place correspondante existe deja : c'est une tache
`de_novo_design`, pas un verdict d'audit.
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
