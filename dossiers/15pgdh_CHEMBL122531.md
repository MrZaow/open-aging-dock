# Audit IA — `CHEMBL122531` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL122531`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1ccccc1N1CCN(Cc2ccc3oc(=O)ccc3c2)CC1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.454 kcal/mol`** (conformations : `-10.805` / `-10.103` kcal/mol)
- Dispersion inter-conformations : `0.702 kcal/mol`
- Nouveaute : Tanimoto max `0.2162` · QED `0.6878`
- Contacts de poche : `14` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE210_A, LEU139_A, MET143_A, NAD302_A, PHE185_A, SER138_A, THR246_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 334.42` · `AlogP = 3.42` · `QED = 0.69` · `PSA = 36.69` · `HBA/HBD = 4/0` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| D(4) dopamine receptor | Homo sapiens | `Ki` | **`63 nM`** |
| Dopamine receptors; D2 & D4 | Homo sapiens | `Ki` | **`1212 nM`** |

> Hors-cible le plus puissant : **D(4) dopamine receptor a `63 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL122531` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : ligand D4 a `63 nM`, sur chassis coumarine-arylpiperazine.**

`Ki = 63 nM` sur le recepteur D4.2 humain clone (deplacement de [3H]spiperone en cellules CHO) — une liaison directe, sur recepteur clone : la mesure est propre. C'est sous le seuil de `100 nM` du projet.

La seconde entree, `Ki = 1212 nM` contre D2L, donne une selectivite D4/D2 de **19**. C'est un ligand D4-preferentiel caracterise.

La molecule cumule les deux pharmacophores les plus charges du vivier : une **coumarine** (17 molecules) et une **o-tolylpiperazine** (les arylpiperazines sont 9 dans le vivier). Dans ce meme vivier, `CHEMBL123031`, qui ne differe que par un chlore supplementaire sur l'aryle, est a `5.4 nM` sur D4 : **un facteur 12 pour un atome, et `0.221 kcal/mol` d'ecart au score d'amarrage.**

**Serie coumarine : prediction posee, puis verifiee.** Au lot precedent j'ai releve que le vivier 15-PGDH contient **17 coumarines** (9.3 % des 183 molecules) et que les deux seules alors dotees d'une mesure de monoamine oxydase etaient des inhibiteurs nanomolaires de la MAO-B. J'avais formule la prediction que les autres le seraient aussi. Elle se verifie : sur les **4 coumarines du vivier qui portent aujourd'hui une mesure MAO-B, les 4 sont nanomolaires** —

| Molecule | MAO-B | MAO-A | Selectivite |
|---|---|---|---|
| `CHEMBL108697` | **`0.912 nM`** (humain) | `100000 nM` (humain) | `109 000x` |
| `CHEMBL109085` | **`1.202 nM`** (humain) | `3311 nM` (rat) | `2 755x` |
| `CHEMBL108928` | **`3.02 nM`** (rat) | `676 nM` (rat) | `224x` |
| `CHEMBL107541` | **`8.71 nM`** | `2291 nM` | `263x` |

Aucune contre-exemple. La coumarine 7-O-benzylee substituee en 3,4 est un pharmacophore MAO-B etabli (PMID `19810674`, *J Med Chem* 2009). **Neuf coumarines du vivier n'ont encore aucune donnee MAO** : un unique essai MAO-A/MAO-B sur ces neuf molecules reglerait la question pour 5 % du vivier, a un cout negligeable devant le criblage deja finance.

Cette molecule n'a pas de mesure MAO. Compte tenu du bilan ci-dessus, c'est precisement le genre de lacune qu'il faudrait combler avant toute decision : elle porte le pharmacophore, elle n'a simplement pas ete testee.

**Fait mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) ; parmi les autres, 28/132 (21 %). Rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*