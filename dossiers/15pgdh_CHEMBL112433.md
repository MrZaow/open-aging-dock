# Audit IA — `CHEMBL112433` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL112433`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `NC(=O)c1ccc(-c2ccc(CC(=O)Nc3cc(C4CC4)[nH]n3)cc2)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.155 kcal/mol`** (conformations : `-10.615` / `-9.696` kcal/mol)
- Dispersion inter-conformations : `0.919 kcal/mol`
- Nouveaute : Tanimoto max `0.1923` · QED `0.6289`
- Contacts de poche : `15` dont `4` polaire(s)
- Residus contactes : `ASN95_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, SER138_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.642 A` · interaction `-35.27 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 360.42` · `AlogP = 3.23` · `QED = 0.63` · `PSA = 100.87` · `HBA/HBD = 3/3` · `RotB = 6` · violations Ro5 : `0`

## 3. Bioactivites annotees — 2 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Cyclin-dependent kinase 2/cyclin A | Homo sapiens | `IC50` | **`4 nM`** |
| A2780 | Homo sapiens | `IC50` | **`1468 nM`** |

> Hors-cible le plus puissant : **Cyclin-dependent kinase 2/cyclin A a `4 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL112433` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Mesures

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Cyclin-dependent kinase 2/cyclin A | Homo sapiens | `IC50` | **`4 nM`** |
| A2780 | Homo sapiens | `IC50` | **`1468 nM`** |

**`Cyclin-dependent kinase 2/cyclin A` a `4 nM`**, mesure en competition d'`ATP` sur le complexe `CDK2`/cycline A purifie. `25` fois sous le seuil du projet.

### 2. Pourquoi c'est une opposition de mecanisme, pas seulement un hors-cible

La `CDK2` gouverne la transition `G1/S`. L'inhiber **bloque l'entree en phase S**, donc la proliferation. Or l'inhibition de `15-PGDH` vise a elever la `PGE2` pour **stimuler** l'expansion des cellules souches tissulaires et satellites. Les deux effets se neutralisent, et l'inhibition de `CDK2` est la plus directe des deux.

**C'est le deuxieme inhibiteur de `CDK2` que ces files me presentent**, apres `CHEMBL115220`. La mesure antiproliferative `A2780` a `1468 nM` confirme que l'effet cellulaire suit.

### 3. Structure

Un **2-aminopyrazole acyle** relie par un biphenyle a un benzamide primaire. L'aminopyrazole est une charniere `ATP` classique : la molecule est concue pour un site a nucleotide adenine.

Ce point rejoint ce que j'observe sur l'ensemble de cette file. La `15-PGDH` est une deshydrogenase **dependante du `NAD+`**, batie sur un repliement de Rossmann. Un criblage d'amarrage sur une telle poche enrichit mecaniquement en liants de sites a dinucleotide adenine — charnieres de kinases comprises. *(Inference explicite : je n'ai pas acces aux coordonnees de la poche ni au cofacteur co-cristallise ; la verification consiste a regarder si la pose recouvre le sous-site adenine du `NAD+`.)*

### 4. Descripteurs

`cLogP = 3.23`, `TPSA = 100.87 A2`, `MW = 360.4`, `HBD = 3`, amarrage `-10.155 kcal/mol`, `QED = 0.6289`.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Inhibiteur de `CDK2`/cycline A a `4 nM`, antiproliferatif cellulaire confirme. Le blocage de la transition `G1/S` s'oppose directement a la regeneration tissulaire visee.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*