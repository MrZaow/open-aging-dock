# Audit IA - `CHEMBL118535` sur `15-PGDH`

- **Candidat** : `15pgdh_CHEMBL118535` - ChEMBL37, phase annoncee `Catalog`
- **InChIKey recalcule depuis le SMILES** : `SKWFVNMXOGFNNC-VDSRIPIWSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

| grandeur | valeur |
|---|---|
| consensus | `-10.075 kcal/mol` |
| conformation 1 (`9PFL`) | `-10.197` |
| conformation 2 (`9PFM`) | `-9.952` |
| contacts | `17`, dont `2` polaires |
| Tanimoto max annonce | `0.1852` |
| QED | **`0.884`** |

## 2. Identite resolue (verifiee cette session)

- **InChIKey exact** -> **`CHEMBL118535`**, sans nom, `max_phase = None`,
  **aucun mecanisme declare**.

## 3. Bioactivites - 2 mesures, 1 cible en nM

| Cible | Mesure | Valeur |
|---|---|---|
| **5-hydroxytryptamine receptor 1A** | `IC50` | **`28 nM`** |

Meme essai de deplacement du `[3H]-8-OH-DPAT` que son jumeau. Meme anomalie
d'unite sur la seconde ligne (`Inhibition = 0.0000944 %`), meme traitement : je
ne la retiens pas et je la signale comme defaut d'import.

## Pourquoi une cible 5-HT1A disqualifie dans CE programme

La 15-PGDH est poursuivie pour **elever la PGE2** et ameliorer la regeneration
et la fonction musculaires (**50 articles** `15-PGDH` + muscle/regeneration,
verifies cette session). Les criteres d'efficacite d'un tel programme sont
comportementaux et moteurs : force de prehension, endurance, activite
locomotrice.

Or le recepteur 5-HT1A gouverne exactement ces lectures :
- `5-HT1A` + `locomotor` : **360 articles** ;
- `5-HT1A` + `hypothermia` : **226 articles** ;
- `5-HT1A receptor agonist` + `behavioral syndrome` : **11 articles**.

Un ligand 5-HT1A a `20-28 nM` modifie la locomotion et la temperature corporelle
de l'animal. **Tout critere moteur mesure sur un animal traite serait lu comme un
effet 15-PGDH alors qu'il viendrait du systeme serotoninergique** - dans un sens
ou dans l'autre, ce qui est pire qu'un simple faux positif : le signe de l'effet
n'est pas previsible.

Par ailleurs, PGE2 et serotonine ne sont pas independants (`prostaglandin E2` +
`serotonin` : **288 articles**), ce qui rend la deconvolution encore plus
difficile.

## 4. La paire

`CHEMBL118535` et `CHEMBL120180` ne different que par la position du cyclohexyle
sur le carboxamide : `-NC1CCCCC1` ici, `-NCC1CCCCC1` chez l'autre. Tanimoto
Morgan **`0.667`**, memes `MW 328.5`, `logP 3.61`, `TPSA 41.1`. Leurs affinites
5-HT1A sont `28` et `20.2 nM`.

Que **les deux** soient arrivees en tete de la file dit quelque chose du vivier :
la file consomme deux creneaux d'amarrage et deux creneaux d'audit pour un seul
chemotype. Un degroupage par squelette de Murcko avant amarrage ferait l'economie
de l'un des deux, et ce lot de 9 en contient **deux paires** de ce type.

## 5. Ce qui est propre

Aucune alerte PAINS ni BRENK. `QED 0.884`, `rotB 2` : molecule rigide et bien
faite - pour sa cible d'origine.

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

