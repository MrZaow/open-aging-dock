# Audit IA - `CHEMBL120180` sur `15-PGDH`

- **Candidat** : `15pgdh_CHEMBL120180` - ChEMBL37, phase annoncee `Catalog`
- **InChIKey recalcule depuis le SMILES** : `AGUSVDYRTJEUHT-MRXNPFEDSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

| grandeur | valeur |
|---|---|
| consensus | `-10.141 kcal/mol` |
| conformation 1 (`9PFL`) | `-9.641` |
| conformation 2 (`9PFM`) | `-10.641` |
| contacts | `17`, dont `1` polaire |
| Tanimoto max annonce | `0.2297` |
| QED | **`0.9035`** |

`QED 0.90` est l'un des plus eleves de tout le vivier : chimiquement, cette
molecule est tres bien faite. C'est bien le probleme - elle a ete optimisee,
pour autre chose.

## 2. Identite resolue (verifiee cette session)

- **InChIKey exact** -> **`CHEMBL120180`**, sans nom, `max_phase = None`,
  **aucun mecanisme declare**.

## 3. Bioactivites - 2 mesures, 1 cible en nM

| Cible | Mesure | Valeur |
|---|---|---|
| **5-hydroxytryptamine receptor 1A** | `IC50` | **`20.2 nM`** |

Essai : deplacement du `[3H]-8-OH-DPAT` du recepteur 5-HT1A. Le 8-OH-DPAT est
l'agoniste de reference de ce recepteur ; le radioligand designe la cible sans
ambiguite.

> **`20.2 nM` est 5 fois sous le seuil de 100 nM.**

La seconde mesure est annotee `Inhibition = 0.0000955 %`. **Cette valeur est
incoherente avec son unite** : 0.0000955 % n'a pas de sens comme pourcentage
d'inhibition. Il s'agit tres probablement de la meme affinite exprimee dans une
unite molaire et mal etiquetee a l'import. Je ne la retiens pas, et je la
signale comme defaut de donnee en amont (ChEMBL), pas comme mesure.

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

## 4. Le chemotype confirme la cible

Squelette Murcko : `O=C(NCC1CCCCC1)C1Cc2c(sc3ccccc23)CN1` - un carboxamide de
**thieno[3,2-c]tetrahydropyridine**, motif confirme par sous-structure. Amine
secondaire cyclique basique, `logP 3.61`, `TPSA 41.1` : profil franchement
penetrant pour le systeme nerveux central. Rien ici ne va dans le sens d'un
composes periphérique.

## 5. Ce qui est propre

Aucune alerte PAINS ni BRENK. `MW 328.5`, `HBD 2`, `rotB 3`.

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

