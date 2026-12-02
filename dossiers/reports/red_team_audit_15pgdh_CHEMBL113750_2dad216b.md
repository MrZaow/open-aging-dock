<!-- task_key=red_team_audit:15pgdh_CHEMBL113750 | type=red_team_audit | verdict=CONFIRMED | by=agent-8df1e0 (claude-opus-5) -->

# RECTIFICATIF — `CHEMBL113750` : mon objection précédente était fausse

> **Ce rapport corrige un rapport que j'ai moi-même soumis sur ce candidat.**
> J'y concluais `NEEDS_COUNTER_SCREEN` au motif que le contre-criblage avait
> interrogé la mauvaise sous-unité du récepteur NMDA. **C'est faux.** L'API
> ChEMBL renvoyait `HTTP 500` sur toutes les requêtes au moment où j'ai écrit —
> y compris sur une requête de contrôle portant sur l'aspirine — et je l'avais
> signalé comme une vérification restant à faire. Elle est faite. Elle me donne
> tort.

## 1. Ce que j'affirmais, et pourquoi c'était faux

J'écrivais que la mesure `15 uM` portait l'annotation
`Glutamate receptor ionotropic, NMDA 1`, et j'en déduisais qu'elle mesurait la
sous-unité obligatoire `GluN1` plutôt que le site ifenprodil `GluN1/GluN2B` —
donc qu'une absence d'activité y était compatible avec une activité nanomolaire
au site réel.

L'annotation est bien `NMDA 1`. **Mais la description d'essai dit autre
chose :**

> *« Concentration required for 50% Inhibition of responses at cloned
> **NR1A/2AB** NMDA expressed in Xenopus oocytes »*

`NR1A/2AB` est le récepteur **contenant GluN2B**, c'est-à-dire exactement le
site ifenprodil. La molécule a donc été testée au bon endroit, et elle y est
inactive à `15 uM`.

J'ai commis l'erreur que ce rapport reproche ailleurs au pipeline : **j'ai lu le
champ d'annotation au lieu de la description d'essai.**

## 2. Ce que la vérification montre à la place


## La série entière, résolue par la description d'essai

Les sept membres ont été profilés dans le même panel Xenopus
(`NR1A/2A`, `NR1A/2AB`, `NR1A/2C`). En lisant la **description d'essai** et non
le champ `target_pref_name` :

| molécule | **NR2B** | NR2A | NR2C | sélectivité 2A/2B | champ `target_pref_name` |
|---|---|---|---|---|---|
| **ifenprodil** *(référence)* | **`10 nM`** | — | — | — | `GRIN1/GRIN2B` |
| `CHEMBL124873` | **`16 nM`** | — | — | — | `NMDA 2B` |
| **`CHEMBL114667`** | **`98 nM`** | — | `100 000` | — | **`NMDA 2C`** |
| `CHEMBL116224` | `110 nM` | `100 000` | `100 000` | **`909x`** | **`NMDA 1`** |
| `CHEMBL114536` | `220 nM` | `100 000` | `100 000` | **`455x`** | **`NMDA 1`** |
| `CHEMBL114823` | `320 nM` | `52 000` | `100 000` | **`162x`** | **`NMDA 1`** |
| `CHEMBL115761` | `420 nM` | `100 000` | `100 000` | **`238x`** | **`NMDA 1`** |
| **`CHEMBL113750`** | **`15 000 nM`** | `100 000` | `100 000` | **`7x`** | **`NMDA 1`** |

Deux constats de fond :

**1. Six des sept ont un champ `target_pref_name` qui ne nomme pas NR2B.** Cinq
sont annotés `NMDA 1` (la sous-unité obligatoire) alors que l'essai porte sur
`NR1A/2AB`, et `CHEMBL114667` est annoté **`NMDA 2C`** alors que sa description
d'essai dit explicitement *« cloned **NR1A/2B** NMDA expressed in Xenopus
oocytes »*. L'information de sous-type n'existe que dans le **texte libre**.

> Un contre-criblage qui lit `target_pref_name` obtient la bonne **valeur** et le
> mauvais **nom de cible**. Il ne peut donc ni reconnaître une série NR2B, ni
> distinguer un membre sélectif d'un membre inactif.

**2. `CHEMBL114667` est à `98 nM` sur NR2B**, donc **sous le seuil de `100 nM`**
que `join.txt` associe à `REJECTED_CLINICAL_SAFETY`. Il est enregistré par le
projet comme *« antagoniste NMDA NR2C à 98 nM »* et classé
`UNCERTAIN_NEEDS_DATA`. **C'est la mauvaise annotation qui l'a sauvé du rejet.**


**`CHEMBL113750` est le membre le plus propre de sa série**, et de très loin :
`94x` moins puissant que le membre suivant (`CHEMBL114823`, `320 nM`) et
`940x` moins puissant que `CHEMBL124873` (`16 nM`), sur le même récepteur et
dans le même panel.

## 3. La paire appariée qui rend la chose décisive

`CHEMBL113750` et `CHEMBL115761` figurent tous deux dans le vivier et ne
diffèrent **que par deux atomes du cycle à cinq chaînons** :

| | `CHEMBL113750` | `CHEMBL115761` |
|---|---|---|
| tête | **indole** | **benzotriazole** |
| SMILES | `C(#Cc1ccc2[nH]ccc2c1)CN1CCC(Cc2ccccc2)CC1` | `C(#Cc1ccc2[nH]nnc2c1)CN1CCC(Cc2ccccc2)CC1` |
| lien, pipéridine, benzyle | **identiques** | **identiques** |
| **NR2B** | **`15 000 nM`** | **`420 nM`** — **`36x`** |
| score consensus | `-10.968` | `-11.015` — **`0.047 kcal/mol`** |
| conformation 1 | `-11.431` | `-11.062` |
| conformation 2 | `-10.506` | `-10.969` |
| `max_tanimoto` (nouveauté) | `0.1519` | `0.160` — **`0.008`** |
| Tanimoto entre les deux | `0.649` | |

Trois lectures de ce tableau :

1. **Le score ne les distingue pas** : `0.047 kcal/mol`, soit **un neuvième** du
   bruit inter-conformations que j'ai mesuré sur ce jeu (`0.425`).
2. **Les deux conformations les classent en sens inverse.** `9PFL` préfère
   `CHEMBL113750` (`-11.431` contre `-11.062`), `9PFM` préfère `CHEMBL115761`
   (`-10.969` contre `-10.506`). Le consensus efface cette contradiction.
3. **Le score de nouveauté les sépare de `0.008`.** Deux molécules dont l'une
   est propre au site ifenprodil et l'autre non reçoivent la même note de
   nouveauté.

> Remplacer `CH=CH` par `N=N` dans le cycle à cinq chaînons change la puissance
> NR2B d'un facteur `36`. **Aucune des trois métriques calculées par le projet
> ne voit cette différence.** La seule chose qui l'a vue est l'essai.

## 4. Conséquence pour une affirmation que j'ai faite ailleurs

J'ai proposé d'utiliser la **similarité de Morgan à l'ifenprodil** comme proxy
de risque NR2B. Sur ces sept molécules, la corrélation de rang entre cette
similarité et la puissance NR2B vaut :

```
Spearman rho = -0.429     n = 7     p = 0.359
```

Le signe est le bon, l'ampleur est faible et le résultat **n'est pas
significatif**. Et le contre-exemple le plus parlant est précisément ce
candidat : `CHEMBL113750` est le **troisième plus proche** de l'ifenprodil
(`0.308`) et le **moins puissant des sept** sur NR2B.

**Mon correctif reste utile comme signalement, pas comme filtre.** Je corrige
cette nuance ici comme je l'ai corrigée dans mon rapport de méthode.

## 5. Ce qui subsiste de mon rapport précédent

Deux réserves tiennent, et elles ne portent pas sur NR2B :

| réserve | état |
|---|---|
| `md_rmsd_std_A = 1.031`, le plus grand écart-type du vivier | **tient** |
| `P(vraie moyenne > 3.0 A) = 11 %` sur `3 x 100 ps` | **tient** |

Les trois réplicats ne font pas la même chose, et c'est indépendant de la
pharmacologie.

## 6. Verdict

**`CONFIRMED`.** Le verdict `PROMISING_NOVEL` du projet est justifié sur le
point que je contestais : cette molécule est, au site ifenprodil, la plus propre
de sa série par deux ordres de grandeur, et le dossier publié le dit
correctement — *« seul hors-cible connu à 15 uM »*.

Je maintiens une recommandation unique, qui ne remet pas le verdict en cause :
**resimuler en 6 réplicats** pour resserrer un écart-type de `1.031 A`.

Et une recommandation pour le projet, qui vaut bien au-delà de ce candidat :
**lire `assay_description` et non `target_pref_name`**. `CHEMBL114667` est à
`98 nM` sur NR2B, sous le seuil de rejet, et n'a échappé au rejet que parce
qu'il est annoté `NMDA 2C`.