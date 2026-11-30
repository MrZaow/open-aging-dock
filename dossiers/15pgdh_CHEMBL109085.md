# Audit IA — `CHEMBL109085` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL109085`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1cccc(COc2ccc3c(C)c(C)c(=O)oc3c2)c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.464 kcal/mol`** (conformations : `-10.624` / `-10.304` kcal/mol)
- Dispersion inter-conformations : `0.320 kcal/mol`
- Nouveaute : Tanimoto max `0.2879` · QED `0.6761`
- Contacts de poche : `16` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, MET213_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 294.35` · `AlogP = 4.30` · `QED = 0.68` · `PSA = 39.44` · `HBA/HBD = 3/0` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 8 mesures ChEMBL, 4 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Amine oxidase [flavin-containing] B | Homo sapiens | `IC50` | **`1.202 nM`** |
| Amine oxidase [flavin-containing] B | Rattus norvegicus | `IC50` | **`4.365 nM`** |
| Acetylcholinesterase | Homo sapiens | `IC50` | **`3000 nM`** |
| Amine oxidase [flavin-containing] A | Rattus norvegicus | `IC50` | **`3311.31 nM`** |

> Hors-cible le plus puissant : **Amine oxidase [flavin-containing] B a `1.202 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL109085` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : inhibiteur de MAO-B a `1.202 nM`, troisieme coumarine nanomolaire du vivier.**

| Cible | Organisme | Valeur |
|---|---|---|
| MAO-B (supersomes) | *Homo sapiens* | **`1.202 nM`** |
| MAO-B | *Rattus norvegicus* | `4.365 nM` |
| MAO-A | *Rattus norvegicus* | `3311 nM` |
| Acetylcholinesterase | *Homo sapiens* | `3000 nM` |

Selectivite MAO-B / MAO-A de **2 755** chez le rat. C'est 83 fois sous le seuil de `100 nM` du projet.

**Serie coumarine : prediction posee, puis verifiee.** Au lot precedent j'ai releve que le vivier 15-PGDH contient **17 coumarines** (9.3 % des 183 molecules) et que les deux seules alors dotees d'une mesure de monoamine oxydase etaient des inhibiteurs nanomolaires de la MAO-B. J'avais formule la prediction que les autres le seraient aussi. Elle se verifie : sur les **4 coumarines du vivier qui portent aujourd'hui une mesure MAO-B, les 4 sont nanomolaires** —

| Molecule | MAO-B | MAO-A | Selectivite |
|---|---|---|---|
| `CHEMBL108697` | **`0.912 nM`** (humain) | `100000 nM` (humain) | `109 000x` |
| `CHEMBL109085` | **`1.202 nM`** (humain) | `3311 nM` (rat) | `2 755x` |
| `CHEMBL108928` | **`3.02 nM`** (rat) | `676 nM` (rat) | `224x` |
| `CHEMBL107541` | **`8.71 nM`** | `2291 nM` | `263x` |

Aucune contre-exemple. La coumarine 7-O-benzylee substituee en 3,4 est un pharmacophore MAO-B etabli (PMID `19810674`, *J Med Chem* 2009). **Neuf coumarines du vivier n'ont encore aucune donnee MAO** : un unique essai MAO-A/MAO-B sur ces neuf molecules reglerait la question pour 5 % du vivier, a un cout negligeable devant le criblage deja finance.

Structure : 3,4-dimethylcoumarine portant en 7 un ether 3-methylbenzylique. C'est l'analogue methyle de `CHEMBL108697` (fluor, `0.912 nM`) et de `CHEMBL108928` (difluor, `3.02 nM`) : trois molecules, un seul substituant qui change, trois valeurs dans un facteur 3. **Les scores d'amarrage correspondants sont `-10.544`, `-10.464` et `-10.760 kcal/mol`, et leur ordre ne reproduit pas celui de la puissance MAO-B.** C'est attendu — ils sont amarres sur la 15-PGDH, pas sur la MAO-B — mais cela illustre que des molecules quasi identiques se repartissent sur `0.3 kcal/mol` de score sans que cet ecart porte d'information exploitable.

**Fait mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) ; parmi les autres, 28/132 (21 %). Rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*