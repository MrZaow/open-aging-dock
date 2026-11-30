# Audit IA — `CHEMBL104201` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL104201`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `N#CC(C#N)=Cc1ccn(C2CCN(Cc3ccccc3)CC2)c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.241 kcal/mol`** (conformations : `-10.318` / `-10.163` kcal/mol)
- Dispersion inter-conformations : `0.155 kcal/mol`
- Nouveaute : Tanimoto max `0.1711` · QED `0.8071`
- Contacts de poche : `15` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 316.41` · `AlogP = 3.76` · `QED = 0.81` · `PSA = 55.75` · `HBA/HBD = 4/0` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 5 mesures ChEMBL, 4 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| D(4) dopamine receptor | Homo sapiens | `Ki` | **`230 nM`** |
| D(3) dopamine receptor | Homo sapiens | `Ki` | **`7000 nM`** |
| D(2) dopamine receptor | Homo sapiens | `Ki` | **`13000 nM`** |
| D(1A) dopamine receptor | Bos taurus | `Ki` | **`14000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est D(4) dopamine receptor a `230 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL104201` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Un accepteur de Michael active, porte par un chassis aminergique.**

Pharmacologie annotee, cinq mesures :

| Cible | Valeur |
|---|---|
| D4.4 humain | `Ki = 230 nM` |
| D3 humain | `Ki = 7000 nM` |
| D2L humain | `Ki = 13000 nM` |
| D1 bovin | `Ki = 14000 nM` |

Le filtre conclut `propre` : la meilleure valeur, `230 nM`, est au-dessus du seuil. Le profil est celui d'un ligand D4-selectif (facteur 30 sur D3, 57 sur D2), ce qui est en soi une pharmacologie centrale assumee mais non disqualifiante a cette puissance.

**Le motif de rejet est structural.** La molecule porte un **dicyanovinyle conjugue** — un 2-(pyrrol-3-ylmethylidene)malononitrile. Le profilage structural le detecte comme alerte Brenk `conjugated_nitrile_group`. Un ylidene-malononitrile est l'un des accepteurs de Michael les plus actives de la chimie medicinale : deux nitriles electro-attracteurs en position geminale rendent le carbone beta fortement electrophile, et l'addition des thiols — glutathion, cysteines de surface — y est rapide et souvent irreversible.

**Trois consequences concretes.**

1. **Depletion du glutathion et liaison covalente non specifique** en administration chronique, ce qui est precisement le regime d'exposition vise par un programme de prevention.
2. **Les valeurs d'affinite rapportees sont fragiles.** Un electrophile reactif dans un essai de deplacement de radioligand sur membranes produit des `Ki` qui dependent du temps d'incubation et de la concentration en thiols du milieu.
3. **Le dosage de la 15-PGDH serait directement menace** : l'enzyme porte des cysteines, et un accepteur de Michael peut l'inactiver de facon non specifique, produisant une inhibition apparente sans aucune reconnaissance de la poche.

Je note que le candidat reunit par ailleurs des descripteurs flatteurs — `QED = 0.807`, `cLogP = 3.76`, aucune alerte PAINS — et une 4-benzylpiperidine, le fragment le plus represente du vivier (26 molecules). **Ni le score d'amarrage ni le QED ne portent l'information decisive ; seul le profilage structural la porte, et il n'est pas dans le pipeline.**

**Contexte mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) contre 28/132 (21 %) ailleurs — rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*