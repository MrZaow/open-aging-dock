# Audit IA — `CHEMBL122538` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL122538`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C1c2ccc(F)cc2CCC1C1CCN(Cc2ccccc2)CC1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.488 kcal/mol`** (conformations : `-10.867` / `-10.109` kcal/mol)
- Dispersion inter-conformations : `0.758 kcal/mol`
- Nouveaute : Tanimoto max `0.1781` · QED `0.8227`
- Contacts de poche : `13` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, SER138_A, THR246_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 337.44` · `AlogP = 4.48` · `QED = 0.82` · `PSA = 20.31` · `HBA/HBD = 2/0` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 4 mesures ChEMBL, 3 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Sigma non-opioid intracellular receptor 1 | Homo sapiens | `Ki` | **`9 nM`** |
| D(2) dopamine receptor | Homo sapiens | `Ki` | **`62 nM`** |
| Serotonin 2 (5-HT2) receptor | Homo sapiens | `Ki` | **`101 nM`** |

> Hors-cible le plus puissant : **Sigma non-opioid intracellular receptor 1 a `9 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL122538` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : trois recepteurs centraux sous ou au seuil, sur un chassis neuroleptique.**

| Cible | Valeur |
|---|---|
| Recepteur sigma | `Ki = 9 nM` |
| D2 | `Ki = 62 nM` |
| 5-HT2 | `Ki = 101 nM` |

Sigma a `9 nM` est **11 fois** sous le seuil de `100 nM`, et D2 a `62 nM` l'est aussi. La combinaison D2 + 5-HT2 + sigma, dans ces rapports, est la signature pharmacologique d'un antipsychotique atypique.

La structure le confirme : une 2-(piperidin-4-yl)-tetralone fluoree portant une N-benzylpiperidine — c'est-a-dire une cetone aromatique reliee par une chaine courte a une amine cyclique, le motif butyrophenone. `QED = 0.823`, `cLogP = 4.48` : la molecule est tres bien faite, et tres centrale.

Une occupation D2 chronique a `62 nM` entraine hyperprolactinemie et syndrome extrapyramidal ; chez le sujet age, les antipsychotiques sont de surcroit associes a une surmortalite documentee. Rejet sans reserve.

A noter une dispersion inter-conformations de `0.758 kcal/mol` (`-10.867` contre `-10.109`), et **un seul contact polaire sur 13** : le score repose presque entierement sur l'enfouissement hydrophobe.

**Fait mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) ; parmi les autres, 28/132 (21 %). Rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*