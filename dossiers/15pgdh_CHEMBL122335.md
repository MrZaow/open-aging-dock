# Audit IA — `CHEMBL122335` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL122335`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Oc1cc2ccccc2cc1Cc1ccccc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.236 kcal/mol`** (conformations : `-10.27` / `-10.203` kcal/mol)
- Dispersion inter-conformations : `0.067 kcal/mol`
- Nouveaute : Tanimoto max `0.2281` · QED `0.7063`
- Contacts de poche : `12` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, SER138_A, TYR151_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 234.30` · `AlogP = 4.14` · `QED = 0.71` · `PSA = 20.23` · `HBA/HBD = 1/1` · `RotB = 2` · violations Ro5 : `0`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Polyunsaturated fatty acid 5-lipoxygenase | Rattus norvegicus | `IC50` | **`7200 nM`** |
| Cyclooxygenase | Bos taurus | `IC50` | **`35000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Polyunsaturated fatty acid 5-lipoxygenase a `7200 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL122335` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Le membre faible de la serie des naphtols — et c'est une vraie information.**

| Cible | Valeur |
|---|---|
| 5-lipoxygenase | `IC50 = 7200 nM` |
| Cyclooxygenase (prostaglandine G/H synthase) | `IC50 = 35000 nM` |

Les deux valeurs sont micromolaires : le filtre conclut `propre`, et ici il a raison sur le fond. **Ce candidat a ete teste sur deux enzymes de la cascade des eicosanoides et y est inactif aux concentrations pertinentes.** C'est une mesure negative, pas une absence de donnee — distinction que le contre-criblage du projet ne fait pas, puisqu'il rend le verdict `propre` dans les deux cas.

**Ce que la serie apprend.** Ce naphtol differe de `CHEMBL122929` (5-LOX `24 nM`) par la seule position de la liaison benzylique sur le noyau naphtalene — isomerie de position pure, meme formule a un methyle pres. **Le facteur sur la 5-LOX est de 300 ; l'ecart au score d'amarrage est de `0.060 kcal/mol`.** C'est, avec la paire de regioisomeres `CHEMBL114667` / `CHEMBL114155`, l'un des deux meilleurs cas de non-discrimination intra-serie que ce vivier fournisse.

**Ce qui empeche un verdict favorable.** Trois mesures seulement, aucune alerte mais aucun profil non plus. `MW = 234.3` et `cLogP = 4.14` pour **12 contacts de poche, le minimum du lot, dont un seul polaire** : la molecule est petite et n'etablit presque aucune interaction specifique dans le modele. Et le probleme redox des naphtols demeure : un phenol etendu peut reduire directement le NAD+ ou interferer avec sa detection.

**Donnees requises : dosage 15-PGDH en format orthogonal, controle d'interference redox, et un panel de base (hERG, CYP) dont rien n'existe aujourd'hui.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*