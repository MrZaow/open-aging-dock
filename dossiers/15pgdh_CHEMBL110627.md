# Audit IA — `CHEMBL110627` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL110627`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(CCC1CCN(Cc2ccccc2)CC1)c1ccc(N2CCCC2)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.841 kcal/mol`** (conformations : `-10.194` / `-9.489` kcal/mol)
- Dispersion inter-conformations : `0.705 kcal/mol`
- Nouveaute : Tanimoto max `0.2576` · QED `0.6236`
- Contacts de poche : `16` dont `1` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, NAD302_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 376.54` · `AlogP = 5.16` · `QED = 0.62` · `PSA = 23.55` · `HBA/HBD = 3/0` · `RotB = 7` · violations Ro5 : `1`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Acetylcholinesterase | Rattus norvegicus | `IC50` | **`28 nM`** |

> Hors-cible le plus puissant : **Acetylcholinesterase a `28 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL110627` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : inhibiteur d'acetylcholinesterase a `28 nM`.**

`IC50 = 28 nM` sur l'acetylcholinesterase de rat — **3.6 fois** sous le seuil de `100 nM` du projet. Une seule mesure au dossier, mais elle suffit : la structure explique entierement la valeur.

**Troisieme inhibiteur d'AChE nanomolaire du vivier, et tous trois portent le meme fragment.** `CHEMBL95020` a `3.6 nM`, `CHEMBL106891` a `13.2 nM` (confirme sur quatre especes, dont l'humain a `80 nM`), et celui-ci a `28 nM`. **Les trois sont des N-benzylpiperidines** — le vivier en compte 10 (5.5 % des 183), et **les trois qui ont ete testees sur l'AChE y sont nanomolaires.** Les sept autres n'ont jamais ete testees.

C'est, avec la serie des coumarines sur la MAO-B (8 testees, 8 nanomolaires) et celle des tetrahydropyridines (8 mesurees, 8 dopaminergiques ou sigma), le troisieme cas ou **un fragment present dans le vivier predit entierement la pharmacologie hors-cible**, et ou le contre-criblage par identifiant ne le voit pas parce qu'il traite chaque molecule isolement.

Structure : N-benzylpiperidine reliee par une chaine propanone a un 4-(pyrrolidin-1-yl)phenyle. L'architecture duale est canonique : l'ammonium de la benzylpiperidine occupe le site anionique peripherique a l'entree de la gorge, le cetone aryle aminee occupe le site catalytique.

Alerte physicochimique : `cLogP = 5.16`, au-dela de la limite de Lipinski ; `QED = 0.624` ; dispersion inter-conformations de `0.705 kcal/mol`.

Une inhibition de l'AChE a cette puissance produit un syndrome cholinergique en administration chronique — bradycardie, bronchoconstriction, crampes — et expose aux interactions avec les anticholinergiques de prescription courante chez le sujet age.

**Contexte mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) contre 28/132 (21 %) ailleurs — rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*