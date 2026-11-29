# Audit IA — `CHEMBL4300673` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL4300673`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(CN1CCC(Cc2ccccc2)CC1)c1ccc2ccccc2c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.456 kcal/mol`** (conformations : `-10.466` / `-10.445` kcal/mol)
- Dispersion inter-conformations : `0.021 kcal/mol`
- Nouveaute : Tanimoto max `0.2308` · QED `0.6092`
- Contacts de poche : `17` dont `2` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, MET213_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `2.572 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 343.47` · `AlogP = 4.98` · `QED = 0.61` · `PSA = 20.31` · `HBA/HBD = 2/0` · `RotB = 5` · violations Ro5 : `0`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Acetylcholinesterase | Homo sapiens | `IC50` | **`9130 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Acetylcholinesterase a `9130 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL4300673` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. L'activite annotee est tres au-dessus du seuil

ChEMBL, interroge cette session : `1` mesure, **`Acetylcholinesterase`, `IC50 = 9130 nM`** (Homo sapiens), soit `9.13 microM`.

Deux ordres de grandeur au-dessus du seuil de `100 nM` du projet : **la molecule est essentiellement inactive sur son seul hors-cible annote.** `0` publication PubMed, aucune alerte `PAINS` ni `Brenk` (catalogues RDKit passes ici).

Aucune raison de rejeter. Mais `1` mesure ne constitue pas un profil : c'est un compose de catalogue qui n'a jamais ete crible. L'absence d'annotation est ici une **absence de donnees**, pas une selectivite demontree.

### 2. Le chassis, lui, est tres renseigne — ailleurs dans cette file

C'est l'element decisif du dossier.

Recherche de sous-structure RDKit sur les 40 molecules de la file : **6 portent le motif 4-benzylpiperidine** — `AI_PERI_07`, `CHEMBL4300673`, `AI_PERI_06`, `AI_PERI_04`, `CHEMBL115761`, `CHEMBL123937`.

Ce candidat en fait partie, aux cotes de deux composes de catalogue a pharmacologie centrale mesuree (`CHEMBL115761`, `NMDA` a `420 nM` ; `CHEMBL123937`, **`sigma-1` a `11 nM`**) et **des trois molecules concues de novo par le projet**.

Autrement dit : le chassis de ce candidat porte, dans cette file meme, une affinite `sigma-1` nanomolaire. Son dossier ChEMBL est vide, mais **son chassis ne l'est pas**. C'est precisement la situation ou l'absence d'annotation induit en erreur.

Tanimoto de Morgan (r=2, 2048 bits) calcules ici contre les molecules de novo du projet :

- `AI_PERI_04` : `0.352`
- `AI_PERI_06` : `0.359`
- `AI_PERI_07` : `0.333`

### 3. Consequence pour la demarche du projet

Deux recommandations qui depassent ce candidat :

1. **Quand le dossier d'activites d'un candidat est vide, interroger le chassis plutot que la molecule.** Une recherche de similarite ChEMBL a `70 %` ou un regroupement par squelette de Murcko donne un profil la ou la fiche molecule ne donne rien. Ici, cela aurait immediatement signale la pharmacologie `sigma-1` et `NMDA` associee au 4-benzylpiperidine.
2. **Le contre-dosage `sigma-1` recommande pour les molecules `AI_PERI` vaut aussi pour ce candidat**, s'il devait etre teste.

### 4. Reserve physico-chimique

`cLogP = 4.98`, `TPSA = 20.31 A2` — la deuxieme plus faible surface polaire de la file — `MW = 343.5`, et **un azote basique**.

La combinaison azote basique + `cLogP 4.98` est celle qui est associee au blocage du canal `hERG` et a l'accumulation lysosomale. Elle impose un contre-dosage avant tout usage chronique.

Et avec `TPSA 20.31 A2` pour `-10.456 kcal/mol`, ce candidat est typique du biais anti-polaire que j'ai mesure sur la file : son score vient en bonne part de l'enfouissement de surface apolaire, pas de la reconnaissance moleculaire.

### 5. Ce qu'il faut mesurer

1. **Dosage enzymatique `15-PGDH`** — jamais fait.
2. **Contre-dosages `sigma-1` et `NMDA`**, imposes par le chassis et non par la fiche du compose.
3. **`hERG`**, impose par azote basique + `cLogP 4.98`.

### 6. Pose

`-10.456 kcal/mol`, **`17` contacts** dont `2` polaires, dynamique `STABLE_BINDER` a `RMSD 2.572 A` — l'un des plus eleves de la file, donc une pose qui se deforme notablement a 310 K.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**. Le seul hors-cible annote est a `9.13 microM`, donc aucun motif de rejet. Mais `1` mesure ChEMBL ne fait pas un profil, et le chassis 4-benzylpiperidine porte dans cette file meme une affinite `sigma-1` a `11 nM`. Dosage `15-PGDH`, contre-dosages `sigma-1`/`NMDA`/`hERG` avant toute conclusion.
---

*Note de methode : ce dossier distingue ce qui est mesure (valeurs ChEMBL et PubMed interrogees en direct, descripteurs et sous-structures RDKit calcules) de ce qui est infere. Les inferences sont signalees comme telles.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*