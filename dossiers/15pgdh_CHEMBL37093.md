# Audit IA - `CHEMBL37093` sur `15-PGDH`

- **Candidat** : `15pgdh_CHEMBL37093` - ChEMBL37, phase annoncee `Catalog`
- **InChIKey recalcule depuis le SMILES** : `FGHRIQKCMVNGAF-UHFFFAOYSA-N`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage (jeu publie du projet)

| grandeur | valeur |
|---|---|
| consensus | `-10.346 kcal/mol` |
| conformation 1 (`9PFL`) | `-10.955` |
| conformation 2 (`9PFM`) | `-9.737` |
| contacts | `15`, dont `1` polaire |
| Tanimoto max annonce | `0.1875` |
| QED | `0.7238` |

**Ecart entre conformations : `1.218 kcal/mol`, le plus eleve du lot.** Le rang
de ce candidat depend entierement de la regle de consensus : sous `9PFL` seul il
serait **premier** des 9 avec `-10.955` ; sous `9PFM` seul il serait **huitieme**.
Voir l'annexe.

## 2. Identite resolue (verifiee cette session)

- **InChIKey exact** -> **`CHEMBL37093`**, sans nom, **aucun mecanisme declare**.

## 3. Bioactivites - 1 mesure, 1 cible en nM

| Cible | Mesure | Valeur |
|---|---|---|
| Serotonin 3 (5-HT3) receptor | `IC50` | `1479.11 nM` |

Essai : deplacement du `[3H]-Q-ICS 205-930`, radioligand 5-HT3 de reference.

> `1479 nM` est **quinze fois au-dessus du seuil de 100 nM**. Pris isolement, ce
> n'est pas une affinite disqualifiante.

## 4. Pourquoi je ne conclus pas

**Le chemotype designe la classe sans ambiguite.** La molecule porte une
**quinuclidine** (`C1CN2CCC1CC2`, confirmee par sous-structure) reliee a un
1,2,4-oxadiazole lui-meme porte par un naphtalene. L'amine pontee basique reliee
a un heterocycle aromatique plan est l'architecture canonique des antagonistes
5-HT3, celle de l'ondansetron et du granisetron (`5-HT3 receptor antagonist` +
`quinuclidine` : **3 articles** en titre/resume, chiffre faible parce que la
relation est si etablie qu'elle n'est plus enoncee).

Autrement dit : la molecule **est** d'une serie 5-HT3, et l'unique valeur
disponible la situe a l'extremite faible de cette serie. C'est compatible avec
un analogue peu actif - et c'est aussi compatible avec un composes dont les
analogues puissants existent et n'ont pas ete rattaches a cette entree.

**Une seule mesure n'etablit pas une selectivite ; elle etablit qu'un seul essai
a ete fait.**

## 5. Ce qu'il faudrait pour trancher

1. **Un panel de contre-criblage**, 5-HT3 inclus, mais aussi les autres cibles
   atteintes par les quinuclidines (recepteurs nicotiniques et muscariniques).
   C'est bon marche et c'est la question ouverte.
2. **Une mesure d'engagement reelle sur la 15-PGDH.** Aucune n'existe pour ce
   candidat, ni pour aucun autre du vivier.
3. **Une dynamique moleculaire** (`md_verdict = None` ici), en lisant l'energie
   d'interaction et pas seulement le RMSD.

## 6. Ce qui est propre

Aucune alerte PAINS ni BRENK. `QED 0.724`.

## Annexe - ce que la paire appariee de ce lot revele sur le consensus

Ce lot contient deux molecules quasi identiques, `CHEMBL120180` et
`CHEMBL118535` : meme squelette thieno-tetrahydropyridine, meme carboxamide,
meme cible, meme puissance (`20.2` contre `28 nM`). Tanimoto Morgan entre elles :
**`0.667`**. Elles ne different que par la position du cyclohexyle sur l'amide.

Le projet les a amarrees toutes les deux. Leurs scores :

| | `9PFL` (conf. 1) | `9PFM` (conf. 2) | consensus (moyenne) |
|---|---|---|---|
| `CHEMBL120180` | `-9.641` | **`-10.641`** | `-10.141` |
| `CHEMBL118535` | **`-10.197`** | `-9.952` | `-10.075` |
| ecart | `0.556` en faveur de 118535 | `0.689` en faveur de 120180 | `0.066` |

**Les deux conformations classent ces deux molecules quasi identiques dans
l'ordre inverse l'une de l'autre.** Sous `9PFL` seul, `118535` devance `120180`
de `0.556 kcal/mol` ; sous `9PFM` seul, `120180` devance `118535` de
`0.689 kcal/mol`. La moyenne les rapproche a `0.066`, mais uniquement parce que
les deux erreurs se compensent.

C'est un **controle interne gratuit** : quand deux molecules a `0.667` de
similarite, de meme cible et de meme puissance, recoivent des classements
opposes selon la conformation, l'ecart mesure le bruit de l'amarrage, pas une
difference reelle. Le vivier contient d'autres paires appariees de ce type ;
les passer en revue donnerait une estimation du bruit **sans amarrer une seule
molecule de plus**, et dirait si le debat `9PFL` seul contre moyenne porte sur
du signal ou sur de la dispersion.

