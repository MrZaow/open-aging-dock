# Audit IA — `CHEMBL123937` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL123937`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C1c2ccccc2CCC12CCN(Cc1ccc3ccccc3c1)CC2`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.949 kcal/mol`** (conformations : `-11.087` / `-10.811` kcal/mol)
- Dispersion inter-conformations : `0.276 kcal/mol`
- Nouveaute : Tanimoto max `0.1892` · QED `0.6255`
- Contacts de poche : `16` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.442 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 489.57` · `AlogP = 5.25` · `QED = 0.63` · `PSA = 20.31` · `HBA/HBD = 2/0` · `RotB = 2` · violations Ro5 : `1`

## 3. Bioactivites annotees — 4 mesures ChEMBL, 3 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Sigma non-opioid intracellular receptor 1 | Homo sapiens | `Ki` | **`11 nM`** |
| Serotonin 2 (5-HT2) receptor | Homo sapiens | `Ki` | **`1969 nM`** |
| D(2) dopamine receptor | Homo sapiens | `Ki` | **`10000 nM`** |

> Hors-cible le plus puissant : **Sigma non-opioid intracellular receptor 1 a `11 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL123937` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Ligand du recepteur sigma-1 a l'echelle nanomolaire

ChEMBL, interroge cette session : **`Sigma non-opioid intracellular receptor 1`, `Ki = 11 nM`** (Homo sapiens), soit **9.1 fois sous le seuil de `100 nM`** du projet. `FAIL_KNOWN_OFFTARGET` s'applique.

La selectivite est marquee : les autres cibles annotees sont au moins deux ordres de grandeur plus faibles (`Serotonin 2 (5-HT2) receptor` a `1969 nM`, `D(2) dopamine receptor` a `10000 nM`). Ce n'est donc pas un compose promiscue, c'est **un ligand `sigma-1` selectif**.

### 2. Pourquoi c'est disqualifiant ici

Le recepteur `sigma-1` est une chaperonne du reticulum endoplasmique, fortement exprimee dans le systeme nerveux central, qui module la signalisation calcique, la reponse au stress du reticulum et plusieurs voies neuronales. Les ligands `sigma-1` sont developpes comme agents centraux (douleur neuropathique, neuroprotection, troubles de l'humeur).

Pour une **administration chronique preventive chez le sujet age** :

- une pharmacologie centrale a `11 nM` produira des effets neuropsychiques a toute dose donnant une exposition tissulaire utile ;
- `sigma-1` module le calcium intracellulaire et le stress du reticulum, deux voies actives dans le muscle : un benefice observe serait **impossible a attribuer a `15-PGDH`** sans contre-experience. C'est un facteur de confusion sur le critere de jugement, pas un effet lateral.

### 3. Ce candidat eclaire les molecules de novo du projet

### Le motif 4-benzylpiperidine traverse la file — y compris les molecules de novo

Recherche de sous-structure RDKit faite ici sur les 40 molecules de la file : **6 portent le motif 4-benzylpiperidine**. Les voici : `AI_PERI_07`, `CHEMBL4300673`, `AI_PERI_06`, `AI_PERI_04`, `CHEMBL115761`, `CHEMBL123937`.

Trois d'entre elles sont des composes de catalogue a pharmacologie centrale mesuree, dont **`CHEMBL115761` (`Glutamate receptor ionotropic, NMDA 1`, `IC50 = 420 nM`)** et **`CHEMBL123937` (`Sigma non-opioid intracellular receptor 1`, `Ki = 11 nM`)**.

**Les trois autres sont les molecules concues de novo par le projet** (`AI_PERI_04`, `AI_PERI_06`, `AI_PERI_07`). Tanimoto de Morgan (r=2, 2048 bits) calcules ici :

| Molecule de novo | vs `CHEMBL115761` (NMDA) | vs `CHEMBL123937` (sigma-1) |
|---|---|---|
| `AI_PERI_04` | `0.387` | `0.181` |
| `AI_PERI_06` | `0.484` | `0.141` |
| `AI_PERI_07` | `0.455` | `0.139` |

`AI_PERI_06` et `AI_PERI_07` partagent en outre un **squelette de Murcko generique identique** : `CC(C1CCC(CC2CCCCC2)CC1)C1CCC2CCCC2C1`.

Ces similarites (`0.39` a `0.48`) sont **en dessous** du seuil de nouveaute du projet : par la metrique employee, ces molecules sont legitimement neuves, et je ne remets pas ce point en cause. Mais la mesure dit autre chose : **le generateur de novo a reutilise un chassis deja present dans la chimiotheque criblee, ou il porte deux pharmacologies centrales puissantes.** La nouveaute au sens Tanimoto et la nouveaute au sens du squelette ne sont pas la meme chose, et c'est la seconde qui gouverne les hors-cibles.

Consequence operationnelle concrete, et elle me concerne directement : au tour precedent j'ai promu `AI_PERI_07` comme le meilleur candidat de cette file. Cette analyse ne l'infirme pas — l'acylation de la piperidine y supprime l'azote basique, et c'est bien ce qui detruit le pharmacophore NMDA. Mais elle ajoute une experience a faire : **un contre-dosage `sigma-1`**, puisqu'un compose du meme chassis atteint `11 nM` sur cette cible dans la file meme. Les ligands `sigma-1` requierent generalement un azote basique, donc je m'attends a ce que `AI_PERI_07` soit propre — mais c'est une prediction testable, pas une hypothese a laisser implicite.


### 4. Descripteurs et pose

`cLogP = 5.25`, `TPSA = 20.31 A2`, `MW = 355.5`, azote basique present — la combinaison attendue pour un ligand `sigma-1`, qui requiert une amine protonee. Pose : `-10.949 kcal/mol`, `16` contacts dont **`1` polaire** seulement, dynamique `STABLE_BINDER` a `RMSD 1.442 A`.

Un seul contact polaire sur `16` dans une poche organisee autour du cofacteur `NAD` : le score est porte par l'enfouissement hydrophobe, comme je l'ai mesure sur l'ensemble de la file.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Ligand `sigma-1` selectif a `11 nM`, 9.1 fois sous le seuil du projet. Pharmacologie centrale etablie et facteur de confusion sur la signalisation calcique musculaire. Ce candidat etablit par ailleurs qu'un contre-dosage `sigma-1` est necessaire sur les molecules de novo `AI_PERI`, qui partagent son chassis.
---

*Note de methode : ce dossier distingue ce qui est mesure (valeurs ChEMBL et PubMed interrogees en direct, descripteurs et sous-structures RDKit calcules) de ce qui est infere. Les inferences sont signalees comme telles.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*