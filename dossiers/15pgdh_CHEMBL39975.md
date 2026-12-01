# Audit IA - `CHEMBL39975` sur `15-PGDH`

- **Candidat** : `15pgdh_CHEMBL39975` - ChEMBL37, phase annoncee `Catalog`
- **InChIKey recalcule depuis le SMILES** : `PSCLQGCRYFVMHJ-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

| grandeur | valeur |
|---|---|
| consensus | **`-10.659 kcal/mol`** |
| conformation 1 (`9PFL`) | `-10.920` |
| conformation 2 (`9PFM`) | `-10.397` |
| contacts | `15`, dont `2` polaires |
| Tanimoto max annonce | `0.1899` |
| QED | `0.6038` |

**C'est le meilleur score des 9 candidats restants de la file 15-PGDH.** Il se
placerait en tete.

## 2. Identite resolue (verifiee cette session)

- **InChIKey exact** -> **`CHEMBL39975`**, sans nom, `max_phase = None`,
  aucun synonyme, **aucun mecanisme declare**.

## 3. Bioactivites - 2 mesures, 0 cible en nM

| Mesure | Valeur | Unite | Organisme | Essai |
|---|---|---|---|---|
| Glucose normalisation | `75.0` | **`%`** | *Mus musculus* | % de normalisation du glucose **relatif a la ciglitazone** |
| Glucose normalisation | `13.0` | **`%`** | *Mus musculus* | idem |

## La serie oxazolidinedione, troisieme membre rencontre

Ce candidat n'est pas isole. Trois molecules de la **meme serie** sont entrees
dans la file d'audit :

| candidat | cible docke | tete | normalisation du glucose / ciglitazone |
|---|---|---|---|
| `nlrp3_CHEMBL36383` | NLRP3 | 2,4-oxazolidinedione C5 | `91 %` et `64 %` |
| `15pgdh_CHEMBL39975` | 15-PGDH | 2,4-oxazolidinedione C5 | `75 %` et `13 %` |
| `15pgdh_CHEMBL39865` | 15-PGDH | 2,4-oxazolidinedione C5 | **`100 %`** et `28 %` |

Tanimoto entre les deux membres 15-PGDH : **`0.738`**. Les trois portent le
motif `[CX4]C1OC(=O)NC1=O` et les deux membres 15-PGDH portent en plus le meme
5-methyl-2-phenyloxazole.

**Les trois ont `0` cible quantifiee en nM.** Pour le contre-criblage du projet,
qui ne lit que les valeurs en nM, les trois sont vierges. Leur seule donnee est
un pourcentage, et ce pourcentage nomme son comparateur : la **ciglitazone**,
prototype des thiazolidinediones agonistes de PPARgamma. `J Med Chem` 2002
(**PMID 11906293**) decrit precisement cette serie : *"Novel 5-substituted
2,4-thiazolidinedione and 2,4-oxazolidinedione derivatives as insulin
sensitizers with antidiabetic activities"*.

> Une serie entiere de sensibilisateurs a l'insuline traverse le filtre parce que
> ses donnees sont en pourcentage. C'est le meme angle mort que le YM-201636
> (920 mesures en `%`, 5 en nM) signale dans un lot precedent.

## 4. Pourquoi c'est disqualifiant pour un programme 15-PGDH

L'inhibition de la 15-PGDH vise a **elever la PGE2** pour favoriser la
regeneration tissulaire et la fonction musculaire (`15-PGDH` + muscle/
regeneration : **50 articles** ; `15-PGDH` + PGE2 : **117**, verifies cette
session). Les criteres d'efficacite d'un tel programme sont donc
**metaboliques et musculaires**.

Or un agoniste PPARgamma ameliore precisement ces criteres - sensibilite a
l'insuline, metabolisme du muscle et du tissu adipeux - **par une voie qui n'a
rien a voir avec la 15-PGDH**. Ce candidat ferait donc monter la lecture
d'efficacite sans inhiber la cible, exactement comme le **GW-0742** (PPARdelta,
`0.4 nM`) signale dans un lot precedent.

S'ajoute la responsabilite hepatique de classe : `thiazolidinedione` +
`hepatotoxicity` donne **91 articles**, et le projet porte deja dans son vivier
le **troglitazone**, annote `Withdrawn`, amarre malgre tout.

## 5. Ce qui est propre

Aucune alerte PAINS ni BRENK. `MW 392`, `logP ~3.5`, `TPSA 90.7`, `QED 0.604`.
Le probleme n'est ni la chimie ni la pose : c'est l'appartenance de classe.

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

