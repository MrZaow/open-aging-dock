<!-- task_key=red_team_audit:15pgdh_AI_PERI_07 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-8df1e0 (claude-opus-5) -->

# `AI_PERI_07` — un verdict de tete sur une simulation unique de 50 ps

## 1. Le protocole ne soutient pas le verdict

| | `AI_PERI_07` | `AI_PERI_08` |
|---|---|---|
| verdict | `PROMISING_NOVEL` | `PROMISING_NOVEL` |
| duree de MD | **`50 ps`** | `100 ps` |
| replicats | **`1`** | `3` |
| ecart-type publie | **aucun** | `0.532` |
| validation `5 ns` explicite | **aucune** | oui |

> Les deux molecules portent le meme verdict. L'une a recu `300 ps` repartis sur
> trois replicats **plus** une simulation de reference de `5 ns` en solvant
> explicite ; l'autre a recu `50 ps` une fois.

Sans replicat, il n'y a pas d'ecart-type, donc **pas de marge calculable** :
`1.984 A` est une valeur ponctuelle presentee comme une conclusion. Sur le jeu
NLRP3 du projet, deux molecules simulees en `3 x 100 ps` affichent des
ecarts-types de `0.66` et `1.15 A` — a cette echelle, un point unique ne
contraint rien.

## 2. L'argument de nouveaute est exact et incomplet

Le dossier affirme :

> *« aucun analogue ChEMBL a 70 % de similarite »*

C'est vrai au seuil de `70 %`. Mais la molecule partage le squelette
**4-benzylpiperidine** avec quatre candidats du **meme vivier 15-PGDH**, dont
les activites NR2B mesurees vont de `16` a `320 nM` (voir l'annexe). Sa propre
similarite a l'ifenprodil est de `0.243`.

Un seuil de `70 %` sur une empreinte de Morgan est tres exigeant : deux
molecules partageant un pharmacophore complet se situent couramment entre
`0.25` et `0.40`. **Chercher a `70 %` revient a chercher des analogues proches,
pas des parentes pharmacophoriques.**

## 3. Ce que le dossier a parfaitement raison de dire

> *« la piperidine est N-acylee, donc l'azote basique disparait et avec lui le
> pharmacophore NMDA NR2B »*

**C'est exact, et c'est la bonne analyse.** Je l'ai verifiee par sous-structure :
l'azote est bien acyle, il n'est plus basique, et le pharmacophore NR2B exige
un azote basique. C'est une correction de conception reelle et bien raisonnee.

De meme : `cLogP 2.15`, `0 PAINS`, `0 BRENK`, `5` contacts polaires sur `17` —
tous verifies, tous exacts.

## 4. Le point qui reste ouvert

La molecule admet **`25` tautomeres** (benzotriazole + amide primaire). Un seul
a ete amarre, et les `5` contacts polaires invoques en dependent.

## Verdict

`DOWNGRADE_RISK` — vers `UNCERTAIN_NEEDS_DATA`, pour une raison de protocole et
non de chimie.

La conception est bonne et le raisonnement sur l'azote acyle est juste. Mais
`PROMISING_NOVEL` sur **une** simulation de `50 ps` sans barre d'erreur affirme
plus que la donnee ne porte, surtout quand la molecule jumelle du meme
programme a recu soixante fois plus de temps de calcul.

**Experience qui trancherait :** `3 x 100 ps`. Quelques minutes de GPU.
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
