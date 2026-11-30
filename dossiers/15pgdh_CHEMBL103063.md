# Audit IA — `CHEMBL103063` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL103063`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(NCCc1ccc(C(F)(F)F)cc1)Nc1cccc2cnccc12`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.785 kcal/mol`** (conformations : `-9.962` / `-9.608` kcal/mol)
- Dispersion inter-conformations : `0.354 kcal/mol`
- Nouveaute : Tanimoto max `0.1974` · QED `0.7143`
- Contacts de poche : `14` dont `2` polaire(s)
- Residus contactes : `GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, PRO183_A, SER138_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 359.35` · `AlogP = 4.62` · `QED = 0.71` · `PSA = 54.02` · `HBA/HBD = 2/2` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Transient receptor potential cation channel subfamily V member 1 | Homo sapiens | `IC50` | **`19 nM`** |

> Hors-cible le plus puissant : **Transient receptor potential cation channel subfamily V member 1 a `19 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL103063` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : antagoniste TRPV1 a `19 nM`.**

`IC50 = 19 nM` en activite antagoniste sur le canal TRPV1 humain exprime en cellules HEK293 — **5 fois** sous le seuil de `100 nM`. C'est une mesure fonctionnelle, pas une simple liaison.

**Deuxieme antagoniste TRPV1 du vivier.** `CHEMBL101751`, audite dans un lot precedent, est a `1.3 nM` et partage le meme chassis : uree disubstituee reliant une **isoquinoline** a un aralkyle porteur d'un groupe trifluoromethyle. La difference tient au bras — phenethyle avec `CF3` directement sur le cycle ici, benzyle avec `OCF3` la-bas — et au facteur 15 qui separe leurs puissances, pour `0.261 kcal/mol` d'ecart au score d'amarrage.

**Pourquoi la classe est disqualifiante, independamment du seuil.** Les antagonistes TRPV1 ont connu un echec clinique caracteristique : **hyperthermie** — le TRPV1 participe a la thermoregulation centrale — et **abolition de la perception de la chaleur nocive**, exposant a des brulures non ressenties. Ce sont des effets a la cible, donc non contournables par optimisation de selectivite. Chez des sujets ages, dont la thermoregulation est deja alteree, une activite TRPV1 a `19 nM` est inenvisageable.

Trois mesures seulement au dossier : aucun panel hERG, CYP ou cytotoxicite. `cLogP = 4.62`, `QED = 0.714`, 14 contacts de poche dont 2 polaires.

**Contexte mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) contre 28/132 (21 %) ailleurs — rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*