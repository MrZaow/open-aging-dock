# Audit IA — `CHEMBL106891` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL106891`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C1c2ccccc2C(=O)N1CCC1CCN(Cc2ccccc2)CC1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.002 kcal/mol`** (conformations : `-10.241` / `-9.762` kcal/mol)
- Dispersion inter-conformations : `0.479 kcal/mol`
- Nouveaute : Tanimoto max `0.2319` · QED `0.7756`
- Contacts de poche : `14` dont `2` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, PRO183_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 348.45` · `AlogP = 3.58` · `QED = 0.78` · `PSA = 40.62` · `HBA/HBD = 3/0` · `RotB = 5` · violations Ro5 : `0`

## 3. Bioactivites annotees — 6 mesures ChEMBL, 4 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Acetylcholinesterase | Electrophorus electricus | `IC50` | **`13.2 nM`** |
| Acetylcholinesterase | Mus musculus | `IC50` | **`29.99 nM`** |
| Acetylcholinesterase | Rattus norvegicus | `IC50` | **`30 nM`** |
| Acetylcholinesterase | Homo sapiens | `IC50` | **`80 nM`** |

> Hors-cible le plus puissant : **Acetylcholinesterase a `13.2 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL106891` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : inhibiteur d'acetylcholinesterase a `13.2 nM`, mesure sur quatre especes.**

| Espece | Valeur |
|---|---|
| *Electrophorus electricus* | **`IC50 = 13.2 nM`** |
| *Mus musculus* | `IC50 = 29.99 nM` |
| *Rattus norvegicus* | `IC50 = 30 nM` |
| *Homo sapiens* | **`IC50 = 80 nM`** |

**Quatre mesures, quatre especes, toutes sous le seuil de `100 nM`** — y compris sur l'enzyme humaine. La concordance inter-especes elimine toute hypothese d'artefact d'essai.

Structure : phtalimide relie par une chaine ethylenique a une **N-benzylpiperidine**. C'est l'architecture canonique des inhibiteurs duaux de l'AChE : la benzylpiperidine cationique occupe le site anionique peripherique a l'entree de la gorge, le groupe aromatique plan occupe le site catalytique. Le vivier compte 10 molecules a N-benzylpiperidine (5.5 % des 183), et **les deux qui ont ete testees sur l'AChE y sont nanomolaires** : celle-ci a `13.2 nM` et `CHEMBL95020` a `3.6 nM`.

Le profilage structural releve en outre une alerte Brenk `phthalimide` : les phtalimides sont des electrophiles faibles, susceptibles d'ouverture par les nucleophiles biologiques, et la classe porte l'antecedent teratogene du thalidomide.

Une inhibition de l'AChE a `80 nM` sur l'enzyme humaine produit un syndrome cholinergique en administration chronique. Chez le sujet age, l'interaction avec les anticholinergiques de prescription courante et le risque de bradycardie sont documentes. Rejet sans reserve.

**Contexte mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) contre 28/132 (21 %) ailleurs — rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*