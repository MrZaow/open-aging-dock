# Audit IA — `CHEMBL123987` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL123987`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `CN1CCN(c2ccc(-c3cccc(CC(=O)NCC#N)c3)cc2)CC1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.915 kcal/mol`** (conformations : `-9.883` / `-9.946` kcal/mol)
- Dispersion inter-conformations : `0.063 kcal/mol`
- Nouveaute : Tanimoto max `0.1899` · QED `0.8425`
- Contacts de poche : `15` dont `3` polaire(s)
- Residus contactes : `ALA146_A, ASN95_A, GLN147_A, GLN148_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET213_A, NAD301_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 348.45` · `AlogP = 2.29` · `QED = 0.84` · `PSA = 59.37` · `HBA/HBD = 4/1` · `RotB = 5` · violations Ro5 : `0`

## 3. Bioactivites annotees — 4 mesures ChEMBL, 4 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Cathepsin K | Homo sapiens | `IC50` | **`10000 nM`** |
| Procathepsin L | Homo sapiens | `IC50` | **`10000 nM`** |
| Cathepsin S | Homo sapiens | `IC50` | **`10000 nM`** |
| Cathepsin B | Homo sapiens | `IC50` | **`10000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Cathepsin K a `10000 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL123987` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Un aminoacetonitrile — donc une ogive covalente reversible — mais contre-crible sur quatre cathepsines et negatif sur les quatre.**

| Cible | Valeur |
|---|---|
| Cathepsine K | `IC50 = 10000 nM` |
| Cathepsine L | `IC50 = 10000 nM` |
| Cathepsine S | `IC50 = 10000 nM` |
| Cathepsine B | `IC50 = 10000 nM` |

Toutes a `10 uM`, donc `propre` pour le filtre — et pour une fois il a raison sur le fond, **parce que ces quatre mesures sont de vrais negatifs** et non une absence de test. C'est l'un des rares candidats de ce vivier dont la selectivite soit documentee sur une famille entiere de cibles. Le contre-criblage du projet ne fait pas cette distinction : il rend `propre` aussi bien ici que pour une molecule jamais testee.

**La reserve porte sur le mecanisme, pas sur ces mesures.** Le groupe terminal est un **aminoacetonitrile** (`-C(=O)NH-CH2-C#N`), l'ogive des inhibiteurs de cathepsine K de type odanacatib : le nitrile forme un **thioimidate covalent reversible** avec la cysteine catalytique. Que la molecule soit inactive sur les quatre cathepsines testees signifie que sa partie de reconnaissance est mal ajustee — pas que l'ogive est inerte. **Le corps humain compte une dizaine de cysteine-proteases supplementaires (caspases, calpaines, legumain, UCHL1, deubiquitinases) qui n'ont pas ete testees**, et un nitrile active y reagira selon la geometrie de chaque site.

**Descripteurs nettement favorables.** `QED = 0.843` ; `cLogP = 2.29`, parmi les plus bas des 186 molecules auditees ; **3 contacts polaires sur 15** ; `max_tanimoto = 0.1899` ; dispersion inter-conformations de `0.063 kcal/mol`. Aucune alerte PAINS.

**Donnees requises : profilage des cysteine-proteases au-dela des cathepsines (a minima legumain et calpaine-1), stabilite en presence de glutathion, et dosage 15-PGDH avec controle de dependance au temps de preincubation** — une ogive covalente donne une `IC50` qui derive avec le temps, et un dosage a point unique ne le montrerait pas.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*