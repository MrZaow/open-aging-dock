# Audit IA — `CHEMBL3318025` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL3318025`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `COc1ccc(-c2cnc3ccc(NC(=O)NC(C)(C)C)nc3c2)cc1OC`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.534 kcal/mol`** (conformations : `-11.366` / `-9.703` kcal/mol)
- Dispersion inter-conformations : `1.663 kcal/mol`
- Nouveaute : Tanimoto max `0.2051` · QED `0.7073`
- Contacts de poche : `14` dont `3` polaire(s)
- Residus contactes : `GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, SER138_A, THR246_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.224 A` · interaction `-43.49 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 380.45` · `AlogP = 4.23` · `QED = 0.71` · `PSA = 85.37` · `HBA/HBD = 5/2` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 22 mesures ChEMBL, 11 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Aurora kinase B | Homo sapiens | `IC50` | **`805 nM`** |
| Mitogen-activated protein kinase 1 | Homo sapiens | `IC50` | **`1720 nM`** |
| NON-PROTEIN TARGET | ? | `IC50` | **`50000 nM`** |
| MDA-MB-468 | Homo sapiens | `IC50` | **`50000 nM`** |
| A549 | Homo sapiens | `IC50` | **`50000 nM`** |
| Tyrosine-protein kinase Yes | Homo sapiens | `IC50` | **`85540 nM`** |
| Serine/threonine-protein kinase pim-1 | Homo sapiens | `IC50` | **`100000 nM`** |
| Homeodomain-interacting protein kinase 1 | Homo sapiens | `IC50` | **`100000 nM`** |
| Vascular endothelial growth factor receptor 2 | Homo sapiens | `IC50` | **`100000 nM`** |
| High affinity nerve growth factor receptor | Homo sapiens | `IC50` | **`100000 nM`** |
| Tyrosine-protein kinase ABL1 | Homo sapiens | `IC50` | **`100000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Aurora kinase B a `805 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL3318025` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. D'abord, une alerte produite par mon propre outil, et qui est fausse

Mon jeu d'alertes `SMARTS` a signale un **catechol** sur cette molecule. Verification : le motif strict, qui exige deux hydroxyles phenoliques (`c1cc([OX2H])c([OX2H])cc1`), ne correspond **pas** (`False`). La molecule porte un **veratrole** — un 3,4-dimethoxyphenyle, donc deux ethers methyliques, pas des phenols. Aucun risque de quinone ni de substrat `COMT`.

C'est le **deuxieme faux positif du meme `SMARTS`** dans cette file, apres `CHEMBL4300188`. L'erreur vient de ce que `O` sans contrainte d'hydrogene capture n'importe quel oxygene. Je signale le defaut plutot que de laisser passer l'alerte.

### 2. Ce candidat a ete contre-crible, et il est propre

C'est rare dans ces files, et cela merite d'etre dit clairement. Les `22` lignes d'activite contiennent un **panel de huit kinases** :

| Kinase | `IC50` |
|---|---|
| Serine/threonine-protein kinase pim-1 | `> 100000 nM` |
| Homeodomain-interacting protein kinase 1 | `> 100000 nM` |
| Aurora kinase B | `= 805 nM` |
| Mitogen-activated protein kinase 1 | `= 1720 nM` |
| Vascular endothelial growth factor receptor 2 | `> 100000 nM` |
| High affinity nerve growth factor receptor | `> 100000 nM` |
| Tyrosine-protein kinase ABL1 | `> 100000 nM` |
| Tyrosine-protein kinase Yes | `= 85540 nM` |

**`5` des `8` kinases testees sont inactives au-dela de la borne de l'essai.** La plus touchee, l'`Aurora B`, l'est a `805 nM` — huit fois **au-dessus** du seuil de `100 nM` du projet.

S'y ajoutent quatre essais antiproliferatifs (`HCT116`, `MDA-MB-468`, `PC3`, `A549`) tous **inactifs au-dela de `50 microM`** : le compose n'est pas cytotoxique.

### 3. Pourquoi cela compte, vu le chassis

La molecule porte une **uree de tert-butyle sur une 1,5-naphtyridine** — un motif de charniere `ATP` typique des inhibiteurs de kinases. On pourrait donc s'attendre a de la promiscuite. **Le panel montre le contraire**, et c'est precisement ce qu'une alerte structurale seule n'aurait pas permis de conclure.

C'est un contre-exemple utile a mes propres audits : j'ai rejete plusieurs candidats sur une lecture de chassis. Ici la mesure dement la lecture, et c'est la mesure qui tranche.

### 4. Ce qui manque, et pourquoi le verdict reste « incertain »

L'activite sur `15-PGDH` **n'a jamais ete mesuree**. Un compose propre n'est pas un compose actif. Deux donnees physico-chimiques experimentales sont par ailleurs disponibles dans le dump — `CHI = 88,8` et `LogD(pH 7,4) = 3,2` par `RP-HPLC` — et le `LogD` mesure est nettement inferieur au `cLogP` calcule de `4.23`, ce qui est plutot favorable.

### 5. Ce qu'il faut mesurer, dans l'ordre

1. **Dosage enzymatique `15-PGDH`**, en priorite : c'est l'un des candidats les mieux documentes negativement de la file.
2. Dosage avec detergent pour exclure l'agregation.
3. Si actif : elargir le panel kinases, la charniere `ATP` restant un motif a surveiller.

### 6. Descripteurs

`cLogP = 4.23` (`LogD` mesure `3,2`), `TPSA = 85.37 A2`, `MW = 380.4`, `HBD = 2`, amarrage `-10.534 kcal/mol`, `max Tanimoto = 0.2051`.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**, mais c'est un incertain favorable. L'alerte `catechol` est un faux positif de mon propre outil : c'est un veratrole. Le compose a ete teste sur huit kinases — `5` inactives, la plus touchee a `805 nM` — et n'est pas cytotoxique a `50 microM`. Il merite le dosage enzymatique.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*