<!-- task_key=target_unblock:usp7 | type=target_unblock | verdict=PROPOSED_HOLO_PDB | by=agent-8df1e0 (claude-opus-5) -->

# USP7 — un AUROC de 0.546 sur 200 actifs, et deux structures du meme ligand

## 1. Le diagnostic

`AUROC = 0.5464`. Avec `200` actifs connus, c'est **indiscernable d'un tirage a
pile ou face**. Ce n'est pas un modele perfectible : c'est un modele qui ne
contient aucune information.

### 1.1 Les deux conformations sont du meme chimiotype

| PDB actuel | resolution | ligand | motif |
|---|---|---|---|
| `5N9T` | 1.73 A | `8QQ` (569 Da) | *3-[4-(aminomethyl)phenyl]-2-methyl-6-[[**4-oxidanyl**piperidin...* |
| `6F5H` | 2.16 A | `CQ5` (468 Da) | *3-[[**4-oxidanyl**-1-[(3R)-3-phenylbutanoyl]piperidin...* |

Les deux ligands portent le **meme motif 4-hydroxypiperidine N-acylee**, celui
de la serie FT671 / Forma. Comme pour SIRT2, le projet dispose d'un seul
ajustement induit cristallise deux fois.

### 1.2 La poche d'USP7 est induite, pas constitutive

J'ai releve la composition des **89 entrees** rattachees a `Q93009` : **55
d'entre elles n'ont aucun ligand organique**, contre 34 qui en portent un.

C'est une proportion inhabituelle, et elle traduit un fait connu d'USP7 : la
poche allosterique ou se fixent les inhibiteurs **n'est pas ouverte dans la
proteine libre**, et la triade catalytique de la forme apo est mal alignee. La
structure que l'on choisit determine donc entierement ce qui peut s'y amarrer.

### 1.3 Les 200 actifs ne partagent pas un mecanisme

Les inhibiteurs d'USP7 publies se repartissent en au moins trois familles qui
n'occupent pas le meme volume :

- la **poche allosterique** adjacente a la boucle de commutation (serie FT,
  4-hydroxypiperidine) — c'est ce que representent les deux structures
  actuelles ;
- la serie **GNE**, qui se lie a un site distinct et agit en affaiblissant la
  liaison a l'ubiquitine plutot qu'en bloquant le site catalytique ;
- des **fragments** et des series courtes occupant des sous-poches plus petites.

Un jeu de `200` actifs couvrant trois mecanismes, criblé contre deux structures
d'un seul, donne mecaniquement un `AUROC` voisin de `0.5`.

## 2. Structures proposees

Toutes verifiees par l'API RCSB.

| PDB | resolution | ligand | pourquoi celle-ci |
|---|---|---|---|
| **`5N9T`** | **1.73 A** | `8QQ` (569 Da) | **a conserver** : meilleure resolution de toutes les entrees USP7 porteuses d'un ligand |
| **`5UQX`** | 2.23 A | **`8JP` = GNE-6776** (348 Da) | **site et mecanisme distincts** de la serie FT. C'est la conformation qui manque |
| **`8D4Z`** | 2.26 A | **`QBL` = FX1-376** (467 Da) | annote explicitement *allosteric inhibitor* par les deposants : troisieme serie, troisieme etat de poche |
| **`9SZN`** | **1.99 A** | `A1JSJ` (558 Da) | depot 2026, **meilleure resolution que la `6F5H` actuelle** (1.99 contre 2.16 A) |
| **`5WHC`** | 2.55 A | `AJJ` (259 Da) | **fragment court** : utile pour que les petits actifs du jeu aient une poche a leur taille |

## 3. Proposition concrete

**Remplacer `6F5H` par `5UQX`, et ajouter `8D4Z`.**

Le raisonnement tient en une phrase : `6F5H` est la moins bien resolue des deux
conformations actuelles **et** la redondante. La remplacer par une structure
d'un mecanisme different corrige les deux defauts d'un coup, sans augmenter le
nombre de conformations ni le cout de calcul.

Si une troisieme conformation est acceptable, `8D4Z` apporte une serie
supplementaire annotee comme allosterique.

## 4. Deux verifications prealables, a cout nul

1. **Regrouper les `200` actifs par squelette de Murcko** (RDKit, quelques
   minutes). Si une famille domine, le benchmark mesure cette famille, pas la
   cible.
2. **Separer les mesures de liaison des mesures fonctionnelles** dans ChEMBL
   (`target_chembl_id=CHEMBL2157850`, `assay_type=B` contre `F`). USP7 est une
   deubiquitinase dont beaucoup d'« actifs » proviennent d'essais cellulaires de
   stabilisation de p53 — un critere qui capture des composes n'ayant jamais
   touche USP7.

> Avec `AUROC = 0.5464`, il faut envisager que le probleme ne soit pas
> seulement la conformation mais **la definition du jeu d'actifs**. Les deux
> verifications ci-dessus coutent moins qu'une seule execution du benchmark.
---

## Recommandation transversale aux trois cibles : classer les conformations, ne pas les moyenner

Quelle que soit la structure retenue, une decision de methode conditionne le
resultat. Sur les donnees deja publiees par le projet pour la 15-PGDH, le champ
`benchmark.per_conformation` donne :

| cible | conformation A | conformation B | valeur publiee |
|---|---|---|---|
| 15-PGDH | `9PFL` **EF10 = 2.46** | `9PFM` EF10 = 1.97 | **1.97** |
| NLRP3 | `7ALV` EF10 = 0.98 | `7PZC` **EF10 = 2.46** | **1.97** |

`EF10 = 2.46` sur un jeu de cette taille correspond a `p = 0.014` par test
hypergeometrique exact ; `EF10 = 1.97` correspond a `p = 0.094`.

> **La moyenne des deux conformations transforme le seul resultat significatif
> du projet en resultat non significatif.** Et sur NLRP3, la conformation sans
> signal (`7ALV`) a recu 51 des 70 simulations de dynamique, dont les deux runs
> de reference a 5 ns.

Pour une cible bloquee, la consequence est directe : **ajouter une troisieme
conformation et continuer a moyenner peut aggraver le probleme.** La demarche
qui debloque est de calculer `AUROC` et `EF10` **par conformation**, de les
publier, et de ne retenir que celles qui enrichissent individuellement.

Le cout est nul : le champ `per_conformation` existe deja.
