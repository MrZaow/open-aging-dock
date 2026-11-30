# Audit IA — `CHEMBL3317463` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL3317463`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `N#Cc1cnn(C(=O)NCc2ccc(-c3ccccc3)cc2)c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.392 kcal/mol`** (conformations : `-10.407` / `-10.377` kcal/mol)
- Dispersion inter-conformations : `0.030 kcal/mol`
- Nouveaute : Tanimoto max `0.25` · QED `0.8074`
- Contacts de poche : `12` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, SER138_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 302.34` · `AlogP = 3.18` · `QED = 0.81` · `PSA = 70.71` · `HBA/HBD = 4/1` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 2 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Unchecked | ? | `Ki` | **`5000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Unchecked a `5000 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL3317463` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Le filtre conclut `propre`. La seule mesure est un `Ki` de `5000 nM` sur une cible annotee `Unchecked`, et c'est en realite la FAAH.**

Les deux entrees ChEMBL de cette molecule donnent `Ki = 5000 nM` contre un champ `target_pref_name` valant **`Unchecked`**. Seul le descriptif d'essai permet d'identifier la cible : *inhibition de la FAAH de rat recombinante (mutant deltaTM) exprimee en E. coli*. Le contre-criblage, qui ne lit pas les descriptifs, ne peut ni nommer la cible ni la retenir.

**Pourquoi c'est important ici.** Cette molecule appartient a la serie des N-acylpyrazoles inhibiteurs de FAAH, dont j'ai audite d'autres membres dans ce projet : deux d'entre eux sont actifs a `17 nM` et `130 nM`, et **tous portent la meme annotation `Unchecked`**. Le vivier contient donc, dans une meme serie, des inhibiteurs FAAH nanomolaires et leur temoin negatif — celui-ci, a `5000 nM` — et le contre-criblage les traite tous de la meme facon : aucune alerte, pour aucun.

**Ce candidat precis est donc, de facon un peu paradoxale, le plus propre de la serie** : `5000 nM` sur FAAH est une vraie mesure d'inactivite, pas une absence de donnee. C'est le temoin negatif pharmacologique de sa propre serie.

Descripteurs favorables : `QED = 0.807`, `MW` modeste, dispersion inter-conformations de `0.030 kcal/mol` — l'un des scores les plus reproductibles du vivier. Aucune alerte PAINS.

**Ce qui empeche un verdict favorable.** Seulement 2 mesures, toutes deux sur la meme cible. Le nitrile aromatique porte sur le pyrazole est un accepteur de Michael faible mais reel, et les N-acylpyrazoles sont des agents d'acylation de serines catalytiques — c'est le mecanisme meme par lequel leurs congeneres inhibent la FAAH. **Une molecule concue comme agent d'acylation de serine-hydrolase ne devrait pas etre declaree propre sur la foi d'un seul essai negatif.**

**Donnees requises : panel de serine-hydrolases (profilage ABPP si possible), stabilite en plasma, et dosage enzymatique direct sur la 15-PGDH.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*