# Audit IA - `ELN-441958` sur `NLRP3`

- **Candidat** : `nlrp3_BROAD_01591` - BroadHub `BROAD_01591`, amarre par `windows-arm64`
- **Phase annoncee par la file** : `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `ARYQHSWJGHCGJS-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

| grandeur | valeur |
|---|---|
| consensus | `-10.155 kcal/mol` |
| conformation 1 (`9PFL`) | `-10.705` |
| conformation 2 (`9PFM`) | `-9.606` |
| contacts de poche | `6`, dont `2` polaires |
| Tanimoto max annonce | `0.1786` |
| QED | `0.4817` |

Note au passage : les deux conformations s'ecartent de **`1.099 kcal/mol`**, au-dessus
de la mediane du vivier. Le classement de ce candidat depend donc de la regle de
consensus retenue, point que j'ai documente par ailleurs.

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact**, recalcule localement depuis le SMILES.
- Entree ChEMBL : **`CHEMBL1254945`**, `max_phase = None`, **aucun mecanisme
  declare** dans `mechanism.json`.
- Le nom porte par la file, `ELN-441958`, est **exact** : c'est un composes
  d'Elan Pharmaceuticals, et la litterature le confirme sous la graphie sans
  tiret (`ELN441958` : 2 articles PubMed ; `ELN-441958` : 0 - le tiret suffit a
  faire manquer la recherche).

## 3. Bioactivites - 18 mesures, 1 cible quantifiee en nM

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| **B1 bradykinin receptor** | *Homo sapiens* | `Ki` | **`0.26 nM`** |

Essai : deplacement du `[3H]Lys0-des-Arg9-BK` sur le recepteur B1 humain.

> **`0.26 nM` est 385 fois sous le seuil de 100 nM.** C'est une des affinites les
> plus fortes rencontrees dans tout ce vivier.

## 4. Le reste des mesures : un profil de candidat-medicament abouti

| Mesure | Valeur | Espece | Lecture |
|---|---|---|---|
| Biodisponibilite orale | `57 %` | rat (10 mg/kg) | bonne |
| Biodisponibilite orale | `100 %` | singe rhesus (5 mg/kg) | complete |
| Demi-vie | `1.7 h` / `3.9 h` | rat / singe iv | exploitable |
| Clairance | `16` / `8.2 mL.min-1.kg-1` | rat / singe | faible a moderee |
| **ED50 anti-hyperalgesique** | **`3 mg/kg`** | **singe rhesus** | **efficacite in vivo demontree** |
| Liaison aux proteines plasmatiques | `95.72`, `95.82`, `99.05 %` | ADMET AstraZeneca | fraction libre ~1-4 % |

Ce n'est pas une sonde de criblage : c'est un **composes optimise, caracterise
jusqu'au primate**. La source est `J Pharmacol Exp Ther` 2007, **PMID 17470643** :
*"Pharmacological, pharmacokinetic, and primate analgesic efficacy profile of the
novel bradykinin B1 Receptor antagonist ELN441958"* - le titre decrit exactement
les mesures ci-dessus.

Deux lignes residuelles sans portee : inhibition du SARS-CoV-2 a `11-30 %` et
HDAC6 a `17 %` / `-7.2 %`, issues de criblages pangenomiques. Ce sont des bruits
de fond, je ne les retiens pas.

## 5. Pourquoi c'est disqualifiant, et precisement ici

Le recepteur B1 de la bradykinine n'est pas un hors-cible quelconque. C'est **le
recepteur inductible du systeme kinine** : quasi absent des tissus sains, il est
surexprime par l'inflammation. Verifie cette session sur PubMed
(Titre/Resume) : `"bradykinin B1 receptor" AND "inducible"` -> **29 articles** ;
`"bradykinin B1 receptor" AND ("interleukin-1" OR "IL-1beta")` -> **18 articles**.

**Ce qui l'induit est l'IL-1beta.** C'est-a-dire la cytokine que l'inflammasome
NLRP3 existe pour produire. Le candidat se place donc **en aval de NLRP3, dans la
meme boucle inflammatoire**.

Les consequences pour ce programme sont directes :

1. **Dans un modele inflammatoire in vivo**, il est deja demontre actif :
   ED50 `3 mg/kg` contre l'hyperalgesie thermique induite par la carragenine chez
   le singe. Tout modele d'inflammation employe pour "valider" ce candidat comme
   touche NLRP3 serait positif - pour la mauvaise raison.
2. **Dans un essai cellulaire d'IL-1beta**, l'antagonisme B1 attenue la
   signalisation inflammatoire en aval, donc le signal lu.
3. **A `0.26 nM`**, aucune fenetre de dose ne permet de separer l'effet B1 d'un
   hypothetique effet NLRP3 : le B1 est sature bien avant que l'amarrage
   ne devienne pertinent.

C'est le meme defaut de classe que l'**A-804598** (P2X7, `3.9 nM`) signale dans
un lot precedent, et il est ici plus serre encore d'un facteur quinze.

## 6. Signalement de methode

- Le contre-criblage **aurait du attraper celui-ci** : la cible est bien en nM,
  bien sous 100. Qu'il soit arrive jusqu'a la file d'audit avec un bon score
  signifie que le filtre n'a pas ete applique a cette entree - probablement parce
  que la resolution par le nom `BROAD_01591` ne mene nulle part, alors que
  l'InChIKey recalcule resout en un appel. **C'est le defaut de resolution, pas
  le defaut de donnees.**
- `mechanism.json` renvoie 0 pour cette molecule : l'endpoint que je recommande
  par ailleurs n'aurait pas aide ici non plus. La resolution par InChIKey, si.

## 7. Ce qui est propre

- Aucune alerte PAINS ni BRENK.
- `MW 501.0`, `logP 5.42` (eleve), `TPSA 56.8`, `HBD 0`, `rotB 3`, `QED 0.482`.
  Le `logP` au-dessus de 5 et la liaison plasmatique a `99 %` meriteraient d'etre
  notes si la molecule etait retenue - elle ne l'est pas.
