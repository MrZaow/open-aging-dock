# Audit IA — `CHEMBL111627` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL111627`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(c1ccc(F)cc1)C1CCN(CCC2CC3=CC=CC3C2=O)CC1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.573 kcal/mol`** (conformations : `-10.895` / `-10.252` kcal/mol)
- Dispersion inter-conformations : `0.643 kcal/mol`
- Nouveaute : Tanimoto max `0.1687` · QED `0.7556`
- Contacts de poche : `17` dont `3` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.895 A` · interaction `-42.43 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 353.44` · `AlogP = 3.81` · `QED = 0.76` · `PSA = 37.38` · `HBA/HBD = 3/0` · `RotB = 5` · violations Ro5 : `0`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| 5-hydroxytryptamine receptor 2A | Rattus norvegicus | `Ki` | **`7.079 nM`** |

> Hors-cible le plus puissant : **5-hydroxytryptamine receptor 2A a `7.079 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL111627` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Mesure

`Ki = 7.079 nM` sur le **recepteur `5-HT2A`** (Rattus norvegicus), essai : *Kinetic inhibition constant evaluated by measuring serotonergic activity*. Le seuil du projet est `100 nM` : le compose est **14 fois dessous**.

### 2. Structure coherente avec la mesure

La molecule porte une **4-(4-fluorobenzoyl)piperidine** reliee par un enchainement propyle a une bicyclo-enone. Le fragment 4-fluorobenzoyl-piperidine relie par une chaine a trois carbones est le pharmacophore central des antagonistes `5-HT2A` de reference et des butyrophenones antipsychotiques.

Je verifie ce rapprochement plutot que de l'affirmer : Tanimoto Morgan contre la **ketanserine**, antagoniste `5-HT2A` de reference, **`0.441`** — au-dessus du seuil de nouveaute de `0.4` employe par le projet. Contre l'haloperidol, `0.278`. La recherche de similarite ChEMBL ne renvoie en revanche **aucun** voisin nomme jusqu'a `60 %`, donc je ne revendique pas d'appartenance a une serie clinique : seule la mesure `5-HT2A` est etablie, la lecture structurale la corrobore.

### 3. Consequence

C'est le **troisieme ligand `5-HT2A` a affinite nanomolaire** que je rencontre dans ce projet. Un antagoniste `5-HT2A` a `7.079 nM` est une molecule psychoactive : sedation, prise de poids, effets centraux. Pour une cible peripherique de regeneration tissulaire, c'est une charge hors-cible disqualifiante, et la recurrence de cette pharmacologie dans les files successives suggere que le motif benzoylpiperidine est **enrichi** par le criblage d'amarrage sur cette poche.

### 4. Descripteurs

`cLogP = 3.81`, `TPSA = 37.38 A2`, `MW = 353.4`, `max Tanimoto = 0.1687`, amarrage `-10.573 kcal/mol` avec `3` contacts polaires sur `17`.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Affinite `5-HT2A` de `7.079 nM`, 14 fois sous le seuil, corroboree par un pharmacophore 4-fluorobenzoylpiperidine (Tanimoto `0.441` contre la ketanserine).

---

*Note de methode : ce dossier distingue ce qui est mesure (valeurs ChEMBL et PubMed interrogees en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*