# Audit IA — `CHEMBL120903` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL120903`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C1CC(CN2CCC(C(=O)c3ccc(F)cc3)CC2)Cc2[nH]c3ccccc3c21`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.548 kcal/mol`** (conformations : `-10.219` / `-10.877` kcal/mol)
- Dispersion inter-conformations : `0.658 kcal/mol`
- Nouveaute : Tanimoto max `0.1647` · QED `0.6444`
- Contacts de poche : `17` dont `4` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN147_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, MET143_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.063 A` · interaction `-38.09 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 404.49` · `AlogP = 4.65` · `QED = 0.64` · `PSA = 53.17` · `HBA/HBD = 3/1` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 10 mesures ChEMBL, 4 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| 5-hydroxytryptamine receptor 2A | Rattus norvegicus | `Kd` | **`0.631 nM`** |
| 5-hydroxytryptamine receptor 2B | Rattus norvegicus | `Kd` | **`60.26 nM`** |
| D(2) dopamine receptor | Rattus norvegicus | `Ki` | **`562.34 nM`** |
| 5-hydroxytryptamine receptor 2C | Homo sapiens | `Ki` | **`588.84 nM`** |

> Hors-cible le plus puissant : **5-hydroxytryptamine receptor 2A a `0.631 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL120903` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Mesures

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| 5-hydroxytryptamine receptor 2A | Rattus norvegicus | `Kd` | **`0.631 nM`** |
| 5-hydroxytryptamine receptor 2B | Rattus norvegicus | `Kd` | **`60.26 nM`** |
| D(2) dopamine receptor | Rattus norvegicus | `Ki` | **`562.34 nM`** |
| 5-hydroxytryptamine receptor 2C | Homo sapiens | `Ki` | **`588.84 nM`** |

**`5-hydroxytryptamine receptor 2A` a `0.631 nM`** : `158` fois sous le seuil de `100 nM`. C'est le hors-cible le plus puissant de cette file.

### 2. Un second recepteur qui compte autant que le premier

`5-hydroxytryptamine receptor 2B` a `60.26 nM`, egalement sous le seuil. Le `5-HT2B` est le recepteur dont l'engagement chronique est associe a la **valvulopathie cardiaque** — c'est le motif de retrait de la fenfluramine et de la pergolide. Les cas documentes concernent des **agonistes**, et les essais cites ici mesurent un **antagonisme** ; je ne transpose donc pas le risque tel quel. Mais une affinite de `60.26 nM` sur ce recepteur impose, pour un traitement chronique de longevite, une evaluation cardiaque dediee.

### 3. Structure

Un **4-fluorobenzoyl-piperidine** relie a une tetrahydro-carbazolone. C'est le quatrieme candidat de ces files a porter un fragment benzoylpiperidine **et** une affinite `5-HT2A` nanomolaire. Ce n'est plus une coincidence : ce motif est enrichi par l'amarrage sur cette poche.

### 4. Descripteurs

`cLogP = 4.65`, `TPSA = 53.17 A2`, `MW = 404.5`, amarrage `-10.548 kcal/mol`, `max Tanimoto = 0.1647`, `QED = 0.6444`.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Antagoniste `5-HT2A` a `0.631 nM` et `5-HT2B` a `60.26 nM`, deux affinites sous le seuil, plus `D2` et `5-HT2C` au-dessus du micromolaire fractionnaire. Profil de psychotrope, pas de sonde peripherique.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*