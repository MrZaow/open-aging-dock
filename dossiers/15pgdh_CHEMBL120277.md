# Audit IA — `CHEMBL120277` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL120277`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `c1ccc2cc(-c3cc(C4CCNCC4)n[nH]3)ccc2c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.274 kcal/mol`** (conformations : `-10.586` / `-9.963` kcal/mol)
- Dispersion inter-conformations : `0.623 kcal/mol`
- Nouveaute : Tanimoto max `0.1515` · QED `0.7496`
- Contacts de poche : `13` dont `2` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.235 A` · interaction `-31.88 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 277.37` · `AlogP = 3.70` · `QED = 0.75` · `PSA = 40.71` · `HBA/HBD = 2/2` · `RotB = 2` · violations Ro5 : `0`

## 3. Bioactivites annotees — 4 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL120277` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Quatre mesures, toutes en `microg/mL`, donc invisibles au filtre

Les `4` lignes d'activite sont des concentrations minimales inhibitrices antibacteriennes :

- *Staphylococcus aureus* FDA 209P : `MIC = 64 microg/mL`
- *Staphylococcus aureus* KMP9 (`SARM`) : `MIC = 64 microg/mL`
- *Escherichia coli* K 901 : `MIC = 64 microg/mL`
- *Escherichia coli* NIHJ JC-2 : `MIC = 128 microg/mL`

Aucune n'est en `nM`, donc le filtre hors-cible du projet conclut « propre ». C'est la **cinquieme fois dans ces files** qu'une unite non nanomolaire rend des donnees reelles invisibles.

### 2. Mais ici, la lecture est rassurante

Converties avec la masse molaire de `277.4`, ces `MIC` correspondent a environ **`231` a `461 microM`**. C'est tres faible : au-dela du seuil ou une activite antibacterienne est consideree comme significative, et bien au-dela de toute concentration pertinente pour un inhibiteur enzymatique.

Autrement dit, ces lignes ne sont pas une alerte hors-cible : ce sont **des resultats negatifs**, et il est utile qu'ils soient au dossier. Le compose a ete teste sur quatre souches, dont un `SARM`, sans activite notable.

### 3. Structure

`SMILES` : `c1ccc2cc(-c3cc(C4CCNCC4)n[nH]3)ccc2c1`

Un **3-(naphtalen-2-yl)-5-(piperidin-4-yl)-1H-pyrazole**. Molecule petite (`MW 277.4`, `2` liaisons rotatives seulement), avec un `NH` de pyrazole et une piperidine secondaire basique : deux donneurs/accepteurs bien places pour une reconnaissance specifique, ce qui est preferable a l'enfouissement hydrophobe pur.

RDKit ne releve **aucune alerte `PAINS` ni `Brenk`**. La recherche de similarite ChEMBL ne renvoie aucun voisin nomme ou clinique jusqu'a `60 %` : le candidat est reellement non documente, au sens ou ces files l'entendent rarement.

**Reserve honnete** : l'aminopyrazole associe a une amine basique est un motif frequent dans les inhibiteurs de kinases, et la `NH` libre du pyrazole peut servir de charniere `ATP`. Aucun panel kinase n'existe sur ce compose. *(Inference de chassis, explicite.)*

### 4. Ce qu'il faut mesurer, dans l'ordre

1. **Dosage enzymatique `15-PGDH`**.
2. **Panel kinases restreint**, impose par le motif aminopyrazole / amine basique.
3. `hERG`, la piperidine secondaire etant basique.

### 5. Descripteurs

`cLogP = 3.7`, `TPSA = 40.71 A2`, `MW = 277.4` — le plus petit du lot, `HBD = 2`, `QED = 0.7496`, amarrage `-10.274 kcal/mol`, `max Tanimoto = 0.1515`.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**. Les quatre mesures existantes sont des `MIC` en `microg/mL`, invisibles au filtre, mais ce sont des **resultats negatifs** (environ `231 microM`), pas une alerte. Molecule petite, sans alerte structurale, non documentee, avec une efficacite de ligand plausible : elle merite le dosage enzymatique, assorti d'un panel kinases.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*