# Audit IA — `CHEMBL111352` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL111352`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C1c2sccc2CCC1CCN1CCC(c2noc3cc(F)ccc23)CC1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.509 kcal/mol`** (conformations : `-10.71` / `-10.309` kcal/mol)
- Dispersion inter-conformations : `0.401 kcal/mol`
- Nouveaute : Tanimoto max `0.1685` · QED `0.6174`
- Contacts de poche : `17` dont `4` polaire(s)
- Residus contactes : `ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, NAD302_A, PHE185_A, PRO183_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.736 A` · interaction `-47.36 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 398.50` · `AlogP = 5.04` · `QED = 0.62` · `PSA = 46.34` · `HBA/HBD = 5/0` · `RotB = 4` · violations Ro5 : `1`

## 3. Bioactivites annotees — 7 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| 5-hydroxytryptamine receptor 2A | Rattus norvegicus | `Ki` | **`6.761 nM`** |
| 5-hydroxytryptamine receptor 2C | Homo sapiens | `Ki` | **`69.18 nM`** |

> Hors-cible le plus puissant : **5-hydroxytryptamine receptor 2A a `6.761 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL111352` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Mesures

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| 5-hydroxytryptamine receptor 2A | Rattus norvegicus | `Ki` | **`6.761 nM`** |
| 5-hydroxytryptamine receptor 2C | Homo sapiens | `Ki` | **`69.18 nM`** |

`5-hydroxytryptamine receptor 2A` a **`6.761 nM`** (15 fois sous le seuil) et `5-hydroxytryptamine receptor 2C` a `69.18 nM`.

### 2. La structure nomme la serie

La molecule porte un **3-(piperidin-4-yl)-6-fluoro-1,2-benzisoxazole**, c'est-a-dire le coeur exact de la risperidone. Verification chiffree plutot qu'a l'oeil : Tanimoto Morgan contre la **risperidone** = **`0.494`**, contre la **paliperidone** = `0.476`.

**`0.494` depasse le seuil de nouveaute de `0,40` que le projet applique.** Le pipeline rapporte pourtant `max Tanimoto = 0.1685`, parce qu'il ne compare qu'aux actifs `15-PGDH` connus. Appliquee a la pharmacopee, la meme regle rejetterait ce candidat pour defaut de nouveaute.

La pharmacologie mesuree confirme la lecture structurale : la risperidone est un antagoniste `5-HT2A`/`D2`, et ce composé est `5-HT2A` a `6.761 nM`.

### 3. Consequence

Cinquieme ligand `5-HT2A` nanomolaire de ces files. Un antipsychotique atypique structurellement abouti n'est pas un point de depart pour un inhibiteur peripherique de `15-PGDH` : sedation, effets extrapyramidaux et metaboliques sont les liabilites documentees de la classe.

### 4. Descripteurs

`cLogP = 5.04`, `TPSA = 46.34 A2`, `MW = 398.5`, amarrage `-10.509 kcal/mol`, `QED = 0.6174`.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. `5-HT2A` a `6.761 nM` et `5-HT2C` a `69.18 nM`, sur un chassis benzisoxazole-piperidine a `0.494` de Tanimoto de la risperidone — au-dessus du propre seuil de nouveaute du projet.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*