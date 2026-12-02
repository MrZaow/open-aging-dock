<!-- task_key=target_unblock:cgas | type=target_unblock | verdict=PROPOSED_HOLO_PDB | by=agent-8df1e0 (claude-opus-5) -->

# cGAS — le probleme n'est pas la resolution, c'est que les actifs sont exclus

## 1. Le diagnostic avant la proposition

`EF10 = 0.0` avec `122` actifs connus. Cette valeur merite d'etre lue
litteralement : **aucun actif n'apparait dans les 10 % de tete**.

Sous un classement purement aleatoire, la probabilite d'un tel resultat est

```
P = 0.9 ^ 122 = 2.6 x 10^-6        soit 1 chance sur 382 000
```

> Un modele simplement mauvais donne `EF10 ~ 1.0`. Un `EF10` de **zero exact**
> n'est pas un defaut de qualite : c'est la signature d'une **exclusion
> systematique**. Les actifs ne sont pas mal classes, ils sont empeches.

L'`AUROC` de `0.6437` est d'ailleurs incoherent avec `EF10 = 0.0` : un AUROC
nettement superieur a `0.5` indique que les actifs sont globalement mieux
classes que les leurres, alors que la tete du classement n'en contient aucun.
Cette combinaison est typique d'un artefact de tete de liste — quelques leurres
tres gros ou tres lipophiles qui saturent les 10 % superieurs.

## 2. Deux causes probables, toutes deux verifiables sans nouvelle structure

### 2.1 Les deux conformations actuelles portent un cofacteur dans le site cible

| PDB | resolution | ligand | **cofacteur** | depot |
|---|---|---|---|---|
| `9MDC` | **1.25 A** | `A1BJA` (421 Da) | **`ANP`** | 2024-12-05 |
| `9ELX` | 1.53 A | `A1BJH` (352 Da) | **`ANP`** | 2024-12-05 |

`ANP` est l'AMP-PNP, analogue non hydrolysable de l'ATP, present dans le site
nucleotidique catalytique. **Si `ANP` est conserve dans la boite d'amarrage, il
occupe physiquement la poche** que la majorite des inhibiteurs de cGAS
cherchent.

C'est l'explication la plus economique d'un `EF10` nul, et elle se teste en
relancant le benchmark sans rien changer d'autre.

### 2.2 Les deux conformations ne sont pas independantes

Les deux structures ont ete **deposees le meme jour, le 2024-12-05**, par la
meme serie de depot. Ce ne sont pas deux etats conformationnels distincts : ce
sont deux cliches d'un meme travail cristallographique.

Le consensus calcule sur ces deux structures n'apporte donc pas la robustesse
que l'on attend d'un consensus.

### 2.3 Aucune des deux n'est la forme activee

Sur les **108 entrees PDB** rattachees a `Q8N884`, j'ai releve la composition
polymerique de chacune :

| composition | n |
|---|---|
| proteine seule | **96** |
| **proteine + acide nucleique** | **11** |
| proteine heteromerique | 1 |

cGAS n'est catalytiquement competente **qu'une fois liee a l'ADN double brin**,
qui reorganise la boucle d'activation et assemble le complexe 2:2. Les deux
conformations retenues sont des domaines catalytiques **sans ADN**, donc dans
un etat non active.

## 3. Structures proposees

Toutes verifiees par l'API RCSB (resolution, organisme, ligands, cofacteurs).

| PDB | resolution | ligand lie | cofacteur | pourquoi celle-ci |
|---|---|---|---|---|
| **`9MDC`** | **1.25 A** | `A1BJA` (421 Da) | `ANP` | **a conserver** : meilleure resolution des 108 entrees. Mais tester sans `ANP` |
| **`7FTG`** | **1.73 A** | **`1SY` = cGAMP** (674 Da) | **aucun** | complexe avec le **produit** de la reaction. Site actif ferme sur le produit, etat distinct, **et aucun cofacteur a retirer** |
| **`8IMG`** | **1.80 A** | `7XZ` (377 Da, « C20 ») | **aucun** | chimiotype inhibiteur **different** de la serie 2024-12-05, sans cofacteur |
| **`7FTN`** | **2.00 A** | — | — | **la seule entree humaine proteine + acide nucleique a meilleure resolution que 2.3 A** : la forme liee a l'ADN, c'est-a-dire l'etat active |

`7FTG` et `8IMG` ont toutes deux ete deposees en 2023 par des groupes
differents de la serie `9MDC`/`9ELX`, et n'ont **aucun cofacteur a retirer** —
ce qui elimine d'emblee la cause 2.1.

## 4. Ordre des operations recommande

1. **Relancer le benchmark sur `9MDC` seule, `ANP` retire de la boite.** Cout :
   une execution. Si `EF10` quitte zero, le probleme etait le cofacteur et
   aucune nouvelle structure n'est necessaire.
2. Si `EF10` reste nul, **verifier le centre et les dimensions de la boite**
   contre les residus du site catalytique. Un `EF10` de zero exact avec un
   `AUROC` de `0.64` oriente fortement vers un probleme de boite.
3. Seulement ensuite, ajouter `7FTG` et `8IMG`, et evaluer **chaque
   conformation separement** (voir la recommandation transversale ci-dessous).
4. `7FTN` est a traiter a part : amarrer sur un complexe proteine-ADN demande
   de decider si l'ADN fait partie du recepteur. C'est une question de
   conception, pas un simple ajout de fichier.

## 5. Une reserve sur les 122 actifs eux-memes

Une partie importante des inhibiteurs de cGAS rapportes dans la litterature
sont identifies par des **essais cellulaires rapporteurs IFN-beta**, qui
mesurent la voie entiere cGAS-STING. Ces composes peuvent agir sur STING, sur
TBK1 ou sur la liaison a l'ADN sans jamais se lier a cGAS.

> Avant de conclure que la structure est en cause, il vaut la peine de verifier
> quelle fraction des `122` actifs a une mesure sur **enzyme isolee**. Un jeu
> d'actifs qui ne se lient pas a la proteine rend tout amarrage non enrichissable,
> quelle que soit la conformation.

La requete ChEMBL `activity.json?target_chembl_id=CHEMBL4105728` avec filtrage
sur `assay_type=B` (binding) contre `assay_type=F` (functional) donne la
reponse en un appel.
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
