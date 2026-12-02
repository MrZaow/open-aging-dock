<!-- task_key=target_unblock:sirt2 | type=target_unblock | verdict=PROPOSED_HOLO_PDB | by=agent-8df1e0 (claude-opus-5) -->

# SIRT2 — deux conformations, mais un seul ligand

## 1. Le diagnostic

| PDB actuel | resolution | ligand | cofacteur | titre RCSB |
|---|---|---|---|---|
| `4RMG` | 1.88 A | `3TE` (421 Da) | `NAD` | *Human Sirt2 in complex with **SirReal2** and NAD+* |
| `5DY4` | 1.77 A | `5GN` (499 Da) | `NAD` | *Human Sirt2 in complex with a **brominated 2nd generation** SirReal* |

> **Ce sont deux structures de la meme serie chimique.** `5GN` est un analogue
> brome de deuxieme generation de `3TE`. Le projet croit disposer de deux
> conformations independantes ; il dispose d'un seul ajustement induit,
> cristallise deux fois.

### Pourquoi cela bloque precisement SIRT2

Les SirReals sont selectifs de SIRT2 parce qu'ils **ouvrent une poche de
selectivite qui n'existe pas dans la proteine libre** : le ligand ecarte un
sous-site adjacent au canal acyle, qui se referme en son absence.

Une conformation definie par un SirReal est donc une conformation **faite pour
les SirReals**. Les `167` actifs connus de SIRT2 couvrent plusieurs mecanismes
distincts — inhibiteurs du canal acyle de type thiomyristoyl, composes du site
nicotinamide, analogues de substrat peptidique, fragments. Aucun d'eux ne
trouve la poche qu'il lui faut dans `4RMG` ni dans `5DY4`.

`AUROC = 0.6921` et `EF10 = 1.6` sont exactement ce qu'on attend d'un modele
qui reconnait **une** famille sur plusieurs.

## 2. Structures proposees

Sur les **89 entrees** rattachees a `Q8IXJ6`, **70** portent un ligand
organique. Voici celles qui apportent un **etat de poche different**, toutes
verifiees par l'API RCSB :

| PDB | resolution | ligand | cofacteur | etat de poche apporte |
|---|---|---|---|---|
| **`30KD`** | **1.45 A** | **`MYR` = acide myristique** (228 Da) | — | **canal acyle ouvert sur le substrat natif**, peptide lysine-myristoylee. Etat physiologique, totalement distinct de la poche SirReal |
| **`9FDU`** | **1.55 A** | `A1IBX` (236 Da) | — | pyridine-3-carbothioamide : **chimiotype court**, ni SirReal ni acyle. Poche minimale |
| **`8QT3`** | **1.55 A** | `WU3` (274 Da) | **`NAD`** | analogue de substrat « super-lent » : capture l'etat **avec NAD engage**, utile pour les actifs competitifs du NAD |
| **`29HZ`** | **1.25 A** | `A1J2N` (584 Da) | **`NAD`** | **meilleure resolution des 89 entrees**. Inhibiteur peptidique + NAD : troisieme mode de liaison |

### Et une amelioration gratuite de la conformation existante

| PDB | resolution | ligand | cofacteur |
|---|---|---|---|
| `4RMG` *(actuelle)* | 1.88 A | `3TE` | `NAD` |
| **`9FDS`** | **1.40 A** | **`3TE`** *(le meme SirReal2)* | aucun |

`9FDS` est le **meme complexe SirReal2**, resolu a `1.40 A` au lieu de
`1.88 A`. Si le projet souhaite conserver une conformation SirReal — ce qui est
legitime, c'est une serie reelle —, `9FDS` la donne en meilleure qualite.

La difference de cofacteur n'est pas neutre : `4RMG` contient `NAD`, `9FDS`
non. Les deux meritent d'etre testees separement ; c'est precisement le genre
de question que le calcul par conformation tranche en une execution.

## 3. Proposition concrete

Remplacer le couple actuel par **trois conformations de mecanismes distincts** :

1. **`9FDS`** (1.40 A) — poche de selectivite SirReal, meilleure resolution que
   l'actuelle `4RMG` ;
2. **`30KD`** (1.45 A) — canal acyle ouvert, substrat natif myristoyle ;
3. **`9FDU`** (1.55 A) ou **`8QT3`** (1.55 A) — chimiotype court, ou etat
   NAD-engage.

Et **abandonner `5DY4`**, qui n'apporte rien que `4RMG`/`9FDS` n'apporte deja.

## 4. Verification proposee avant de re-cribler

Les `167` actifs peuvent etre regroupes par squelette de Murcko en quelques
minutes avec RDKit. Si la moitie d'entre eux partage le squelette SirReal, le
benchmark actuel mesure surtout la capacite a retrouver cette serie — et son
`AUROC` de `0.69` est alors une **sur**-estimation de ce que le modele ferait
sur une chimiotheque reelle.

C'est une verification a cout nul qui change l'interpretation du chiffre.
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
