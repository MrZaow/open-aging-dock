# Audit IA — `CHEMBL126437` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL126437`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(CCN1CC=C(c2ccc(F)cc2)CC1)c1ccc(F)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.264 kcal/mol`** (conformations : `-10.634` / `-9.895` kcal/mol)
- Dispersion inter-conformations : `0.739 kcal/mol`
- Nouveaute : Tanimoto max `0.194` · QED `0.7621`
- Contacts de poche : `15` dont `2` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `2.773 A` · interaction `-43.98 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 327.37` · `AlogP = 4.33` · `QED = 0.76` · `PSA = 20.31` · `HBA/HBD = 2/0` · `RotB = 5` · violations Ro5 : `0`

## 3. Bioactivites annotees — 2 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Sigma non-opioid intracellular receptor 1 | Homo sapiens | `IC50` | **`23 nM`** |
| D(2) dopamine receptor | Bos taurus | `IC50` | **`10000 nM`** |

> Hors-cible le plus puissant : **Sigma non-opioid intracellular receptor 1 a `23 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL126437` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Deux motifs disqualifiants, independants l'un de l'autre

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Sigma non-opioid intracellular receptor 1 | Homo sapiens | `IC50` | **`23 nM`** |
| D(2) dopamine receptor | Bos taurus | `IC50` | **`10000 nM`** |

**Hors-cible mesure** : `Sigma non-opioid intracellular receptor 1` a **`23 nM`**, `4` fois sous le seuil. C'est le deuxieme ligand `sigma-1` nanomolaire que ces files me presentent.

**Alerte structurale** : RDKit confirme sur cette molecule une **4-aryl-1,2,3,6-tetrahydropyridine**, c'est-a-dire la sous-structure du `MPTP`. Tanimoto Morgan contre le `MPTP` : `0.326`.

### 2. Pourquoi la tetrahydropyridine est une alerte serieuse et pas cosmetique

Le `MPTP` (1-methyl-4-phenyl-1,2,3,6-tetrahydropyridine) est le toxique qui induit un parkinsonisme irreversible chez l'homme. Le mecanisme est connu et **depend precisement de cette sous-structure** : la `MAO-B` oxyde la tetrahydropyridine en ion pyridinium `MPP+`, que le transporteur de la dopamine concentre dans les neurones nigro-stries, ou il bloque le complexe I mitochondrial.

Toute 4-aryl-tetrahydropyridine `N`-substituee est donc un **substrat candidat de cette bioactivation**. L'oxydabilite depend du substituant sur l'azote et n'est pas garantie — je ne declare pas ce compose neurotoxique. Je dis qu'il porte le motif dont la bioactivation est documentee, et que c'est une experience a faire, pas une hypothese a ignorer : incubation avec `MAO-B` recombinante et recherche du pyridinium par `LC-MS`.

### 3. Le motif n'est pas isole dans cette file

Sur les `40` candidats, **`2` portent une 4-aryl-tetrahydropyridine** : celui-ci et `CHEMBL119273`. Tous deux ont par ailleurs une affinite mesuree pour un recepteur du `SNC`. Le criblage ne filtre donc pas ce toxicophore.

### 4. Descripteurs

`cLogP = 4.33`, `TPSA = 20.31 A2`, `MW = 327.4`, `QED = 0.7621`, amarrage `-10.264 kcal/mol`, `max Tanimoto = 0.194`.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. `sigma-1` a `23 nM`, sous le seuil, **et** presence de la 4-aryl-tetrahydropyridine, sous-structure dont la bioactivation par la `MAO-B` en ion pyridinium est le mecanisme etabli de la neurotoxicite du `MPTP`.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*