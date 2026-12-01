# Audit IA — `CHEMBL3317848` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL3317848`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1ccc(C(=O)Nc2cccc(NC(=O)c3ccccc3)c2)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.761 kcal/mol`** (conformations : `-9.952` / `-9.57` kcal/mol)
- Dispersion inter-conformations : `0.382 kcal/mol`
- Nouveaute : Tanimoto max `0.2833` · QED `0.7398`
- Contacts de poche : `15` dont `1` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, NAD302_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 330.39` · `AlogP = 4.50` · `QED = 0.74` · `PSA = 58.20` · `HBA/HBD = 2/2` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Potassium channel subfamily K member 3 | Homo sapiens | `IC50` | **`3000 nM`** |
| Potassium channel subfamily K member 9 | Homo sapiens | `IC50` | **`30000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Potassium channel subfamily K member 3 a `3000 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL3317848` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Inhibiteur faible du canal potassique TASK-1 — une cible qu'il faut nommer avant de l'ecarter.**

| Cible | Valeur |
|---|---|
| Canal potassique K2P3.1 (**TASK-1**) | `IC50 = 3000 nM` |
| Canal potassique K2P9.1 (**TASK-3**) | `IC50 = 30000 nM` |

Les deux sont micromolaires : `propre` pour le filtre. La selectivite TASK-1 / TASK-3 d'un facteur 10 indique une reconnaissance reelle, quoique faible.

**Pourquoi cette cible merite d'etre relevee.** TASK-1 est un canal potassique a deux domaines P, exprime dans le **myocarde auriculaire**, les corps carotidiens et les motoneurones. Son blocage prolonge la duree du potentiel d'action auriculaire — c'est le mecanisme vise par les antiarythmiques auriculo-selectifs en developpement — et il module la reponse ventilatoire a l'hypoxie. **Chez une population agee, toute pharmacologie cardiaque, meme micromolaire, appelle au minimum un hERG.** Aucun n'existe pour ce candidat.

**Alerte structurale.** La molecule est un **bis-anilide** 1,3-disubstitue : deux fonctions amide secondaires aromatiques sur un meme noyau benzenique. Les bis-anilides sont des liants proteiques non specifiques frequents — leur rigidite et leurs deux donneurs alignes en font de bons partenaires de feuillets beta — et ils figurent regulierement parmi les touches repetees des campagnes de criblage.

`cLogP = 4.50`, `QED = 0.740`, `MW = 330.4`, **15 contacts de poche dont un seul polaire** pour une molecule qui porte deux amides : la pose retenue n'engage donc aucune de ses fonctions polaires, ce qui est peu credible pour une deshydrogenase.

`max_tanimoto = 0.2833`.

**Donnees requises : hERG, panel de canaux cardiaques (Nav1.5, Cav1.2), controle d'agregation colloidale compte tenu du chassis, et dosage 15-PGDH direct.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*