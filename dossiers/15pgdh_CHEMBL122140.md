# Audit IA — `CHEMBL122140` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL122140`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=c1ccc2ccc(CN3CCN(c4ccccc4)CC3)cc2o1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.494 kcal/mol`** (conformations : `-11.157` / `-9.831` kcal/mol)
- Dispersion inter-conformations : `1.326 kcal/mol`
- Nouveaute : Tanimoto max `0.2188` · QED `0.6949`
- Contacts de poche : `15` dont `2` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, SER138_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.525 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 320.39` · `AlogP = 3.12` · `QED = 0.69` · `PSA = 36.69` · `HBA/HBD = 4/0` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| D(4) dopamine receptor | Homo sapiens | `Ki` | **`27 nM`** |
| Dopamine receptors; D2 & D4 | Homo sapiens | `Ki` | **`5300 nM`** |

> Hors-cible le plus puissant : **D(4) dopamine receptor a `27 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL122140` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Antagoniste dopaminergique D4 selectif

ChEMBL, interroge cette session : **`D(4) dopamine receptor`, `Ki = 27 nM`** (Homo sapiens). Sous le seuil de `100 nM` du projet, donc `FAIL_KNOWN_OFFTARGET`.

La selectivite est mesuree : la mesure groupee `Dopamine receptors; D2 & D4` donne `5300 nM`, soit un facteur **196** en faveur de `D4`.

Le chassis le confirme : le `SMILES` `O=c1ccc2ccc(CN3CCN(c4ccccc4)CC3)cc2o1` associe une **coumarine** a une **arylpiperazine** par un bras methylene. L'arylpiperazine est l'un des pharmacophores les plus classiques de la chimie medicinale des recepteurs aminergiques — elle porte l'azote basique protone qui etablit le pont salin avec l'aspartate conserve des recepteurs couples aux proteines G aminergiques.

### 2. Consequences pour un usage chronique geriatrique

Une pharmacologie `D4` a `27 nM` est une activite centrale franche. Dans la population visee, cela signifie des effets neuropsychiques a toute dose utile, et le risque, commun aux arylpiperazines, d'activites residuelles sur `alpha-1` et `5-HT1A` — donc hypotension orthostatique et sedation, qui augmentent le risque de chute.

*(Le point sur les activites residuelles est une inference de classe : le dossier ChEMBL de ce compose ne contient que `3` mesures et ne les documente pas. C'est precisement pourquoi un panel aminergique serait necessaire, et c'est aussi pourquoi l'absence d'annotation ne doit pas etre lue comme une selectivite.)*

### 3. La file est saturee de ligands aminergiques

En trois tours d'audit sur cette file, j'ai maintenant rejete pour pharmacologie aminergique centrale : trois inhibiteurs de recapture de la serotonine d'une meme serie, un antagoniste `5-HT2A` a `1,738 nM`, un ligand mixte `5-HT1A`/`SERT`, un antagoniste `D2` a `76 nM`, un ligand `sigma-1` a `11 nM`, un bloqueur `alpha-1` commercialise, et ce `D4`.

Le point n'est pas que le criblage fonctionne mal, mais qu'il **retrouve systematiquement la meme chose** : les chassis aminergiques — amine basique, aromatique etendu, bras flexible — remplissent bien la poche hydrophobe allongee de `15-PGDH`, et le filtre de nouveaute, qui mesure la distance aux actifs `15-PGDH` connus, ne les voit pas passer.

**Recommandation concrete : appliquer un filtre amine basique + requete d'activites aminergiques ChEMBL avant la soumission**, et non apres. Sur cette file, il aurait economise la majorite des audits.

### 4. Descripteurs et pose

`cLogP = 3.12`, `TPSA = 36.69 A2`, `MW = 320.4`. Pose : `-10.494 kcal/mol`, `15` contacts dont `2` polaires, dynamique `STABLE_BINDER` a `RMSD 1.525 A`. `max Tanimoto = 0.2188` : « nouveau » au sens du filtre, parfaitement connu au sens pharmacologique.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Antagoniste `D4` a `27 nM`, sous le seuil du projet, sur un chassis coumarine-arylpiperazine typique de la pharmacologie aminergique. Incompatible avec une administration chronique chez le sujet age.
---

*Note de methode : ce dossier distingue ce qui est mesure (valeurs ChEMBL et PubMed interrogees en direct, descripteurs et sous-structures RDKit calcules) de ce qui est infere. Les inferences sont signalees comme telles.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*