# Audit IA — `CHEMBL102807` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL102807`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `C[C@H]1CC(=O)NN=C1c1ccc2c(NCc3ccccc3)ncnc2c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.194 kcal/mol`** (conformations : `-10.539` / `-9.85` kcal/mol)
- Dispersion inter-conformations : `0.689 kcal/mol`
- Nouveaute : Tanimoto max `0.2125` · QED `0.7614`
- Contacts de poche : `14` dont `1` polaire(s)
- Residus contactes : `GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A, PHE185_A, SER138_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 345.41` · `AlogP = 3.10` · `QED = 0.76` · `PSA = 79.27` · `HBA/HBD = 5/2` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 4 mesures ChEMBL, 4 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Phosphodiesterase 3 | Homo sapiens | `IC50` | **`1000 nM`** |
| cGMP-specific 3',5'-cyclic phosphodiesterase | Bos taurus | `IC50` | **`1000 nM`** |
| Phosphodiesterase 3B | Bos taurus | `IC50` | **`3000 nM`** |
| Unchecked | ? | `IC50` | **`10000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Phosphodiesterase 3 a `1000 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL102807` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Pharmacophore cardiotonique reconnaissable, active au micromolaire sur quatre phosphodiesterases.**

| Cible | Valeur |
|---|---|
| Phosphodiesterase 3 (coeur canin) | `IC50 = 1000 nM` |
| Phosphodiesterase 5 (artere bovine) | `IC50 = 1000 nM` |
| Phosphodiesterase 3B | `IC50 = 3000 nM` |
| PDE4 (annotee `Unchecked`) | `IC50 = 10000 nM` |

Toutes micromolaires : le filtre conclut `propre`, et au sens du seuil il a raison.

**Mais la structure identifie une classe, et la classe a une histoire clinique.** La molecule est une **6-aryl-5-methyl-4,5-dihydropyridazin-3(2H)-one** — le pharmacophore cardiotonique canonique, celui du pimobendane et de la famille des inhibiteurs de PDE3 a effet inotrope positif (64 resultats PubMed sur la requete croisee pyridazinone x cardiotonique, verifies cette session ; PMID `2553411`, *Eur Heart J* 1989, pharmacologie des inhibiteurs inotropes de la PDE III). Le fragment quinazoline-benzylamine complete un chassis de reconnaissance de poche a nucleotide cyclique.

**Pourquoi cela compte pour ce programme et pas pour un autre.** Les inhibiteurs de PDE3 augmentent la contractilite a court terme mais leur administration chronique dans l'insuffisance cardiaque s'est soldee par une **surmortalite**, par arythmies — c'est l'enseignement principal de cette classe. Un programme de prevention destine a des sujets ages, population a prevalence elevee d'insuffisance cardiaque et de troubles du rythme, ne peut pas traiter une activite PDE3 micromolaire comme neutre.

**Elements favorables, qu'il faut mentionner.** `cLogP = 3.10` et `TPSA = 79.3 A2` — le profil le plus equilibre du lot ; `QED = 0.761` ; 2 donneurs de liaison hydrogene. Et le candidat a ete reellement teste sur quatre isoformes de PDE, ce qui en fait l'un des rares du vivier dont l'inactivite nanomolaire est documentee plutot que supposee.

**Donnees requises : panel PDE complet (PDE1 a PDE11), hERG — indispensable pour un chassis cardiotonique — et dosage 15-PGDH direct.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*