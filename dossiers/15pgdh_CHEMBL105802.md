# Audit IA — `CHEMBL105802` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL105802`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(c1cccc2[nH]ccc12)N1CCN(Cc2ccccc2)CC1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.829 kcal/mol`** (conformations : `-9.882` / `-9.775` kcal/mol)
- Dispersion inter-conformations : `0.107 kcal/mol`
- Nouveaute : Tanimoto max `0.2273` · QED `0.8055`
- Contacts de poche : `14` dont `1` polaire(s)
- Residus contactes : `GLN148_A, GLY184_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, SER138_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 319.41` · `AlogP = 3.13` · `QED = 0.81` · `PSA = 39.34` · `HBA/HBD = 2/1` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 2 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Mitogen-activated protein kinase 14 | Homo sapiens | `IC50` | **`1540 nM`** |
| Unchecked | ? | `IC50` | **`4700 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Mitogen-activated protein kinase 14 a `1540 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL105802` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Inhibiteur faible de p38-alpha MAPK — la meme cible que le seul `PROMISING_NOVEL` deja accepte par le projet.**

| Cible | Valeur |
|---|---|
| MAPK14 (**p38-alpha**) | `IC50 = 1540 nM` |
| p38 MAPK (cible annotee `Unchecked`) | `IC50 = 4700 nM` |

Micromolaire, donc `propre` pour le filtre — et sur le plan du seuil, c'est exact.

**Mais l'identite de la cible impose une mise en relation.** Le jeu public `docs/data.json` contient un verdict `PROMISING_NOVEL` deja accepte pour `15pgdh_BROAD_02565`, dont la raison enregistree est : *inhibiteur p38 alpha/beta MAPK (Phase 3, QED=0.82), 0 alerte ChEMBL majeure, aucun lien 15-PGDH publie*. J'ai resolu ce candidat par son nom au cours de cette session : c'est le **losmapimod**, et sa fiche ChEMBL (`CHEMBL1088752`, similarite Morgan `1.000`) porte **369 mesures dont cinq sous le seuil de `100 nM`** : p38-alpha `Ki = 7.2 nM`, STK24 `Kd = 11 nM`, p38-beta `Ki = 25.12 nM`, MAPKAPK2 `Kd = 27 nM`. **La mention `0 alerte ChEMBL majeure` vient de ce que la requete portait sur l'identifiant `BROAD_02565`, inexistant dans ChEMBL.**

**Et la pharmacologie p38 pose une question de fond a ce programme.** La voie p38 MAPK est requise pour l'activation des cellules satellites musculaires et leur differenciation myogenique (PMID `37923703`, *J Cachexia Sarcopenia Muscle* 2023, activation des cellules satellites par l'axe Pard3-p38 MAPK-TAZ a l'exercice ; 114 resultats PubMed sur la requete croisee p38 x differenciation myogenique). Or l'inhibition de la 15-PGDH vise precisement a relancer ces cellules (PMID `33303683`, *Science* 2021). **Un inhibiteur de p38 s'oppose donc a l'effet recherche** — et le projet a promu le plus puissant d'entre eux.

**Sur cette molecule-ci**, l'activite est 200 fois plus faible que celle du losmapimod, donc le probleme est marginal. Je la classe `UNCERTAIN` et non `REJECTED` pour cette raison. Mais elle sert de point de comparaison : `1540 nM` sur p38 suffit a declencher ma reserve, tandis que `7.2 nM` sur la meme cible n'a declenche aucune alerte du pipeline.

Structure : **benzylpiperazine** portant un indole-4-carboxamide. `cLogP = 3.13`, `QED = 0.806`, `MW = 319.4`, dispersion inter-conformations de `0.107 kcal/mol`. Profil physicochimique sain.

**Donnees requises : panel kinase elargi (p38-beta, MAPKAPK2, JNK), panel aminergique pour le fragment benzylpiperazine, et dosage 15-PGDH direct.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*