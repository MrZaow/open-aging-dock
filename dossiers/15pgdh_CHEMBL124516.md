# Audit IA — `CHEMBL124516` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL124516`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(c1cc2cc(O)cc(O)c2[nH]1)N1CCC(Cc2ccccc2)CC1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.938 kcal/mol`** (conformations : `-9.765` / `-10.111` kcal/mol)
- Dispersion inter-conformations : `0.346 kcal/mol`
- Nouveaute : Tanimoto max `0.2286` · QED `0.6744`
- Contacts de poche : `15` dont `2` polaire(s)
- Residus contactes : `ALA140_A, ALA146_A, GLN147_A, GLN148_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, MET213_A, NAD301_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 350.42` · `AlogP = 3.67` · `QED = 0.67` · `PSA = 76.56` · `HBA/HBD = 3/3` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 4 mesures ChEMBL, 3 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Glutamate receptor ionotropic, NMDA 2B | Rattus norvegicus | `IC50` | **`31 nM`** |
| Glutamate NMDA receptor; GRIN1/GRIN2B | Homo sapiens | `IC50` | **`52 nM`** |
| Glutamate [NMDA] receptor | Homo sapiens | `IC50` | **`106 nM`** |

> Hors-cible le plus puissant : **Glutamate receptor ionotropic, NMDA 2B a `31 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL124516` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : antagoniste NMDA NR2B a `31 nM`.**

| Essai | Espece | Valeur |
|---|---|---|
| NR2B, cellules neocorticales Wistar | *Rattus norvegicus* | **`IC50 = 31 nM`** |
| GluN1/GluN2B, calcium intracellulaire | *Homo sapiens* | `IC50 = 52 nM` |
| Deplacement de [3H]Ro-256981 | *Homo sapiens* | `IC50 = 106 nM` |

Trois essais independants, deux especes, valeurs dans un facteur 3.4. Les deux premieres sont sous le seuil de `100 nM` du projet.

Structure : 4,6-dihydroxy-indole-2-carboxamide porte par une **4-benzylpiperidine**. C'est la version bis-phenolique de `CHEMBL126228` (`25 nM`) et de `CHEMBL123908` (`77 nM`), deja audites : l'ajout d'un second hydroxyle ne change pratiquement rien a la puissance NR2B.

**Bilan de la serie 4-benzylpiperidine, maintenant largement auditee.** Le vivier compte 26 porteurs de ce fragment (14 % des 183). Les valeurs NR2B mesurees parmi eux : `9 nM`, `11 nM`, `25 nM`, `28 nM`, `31 nM`, `74 nM`, `77 nM`, `98 nM`, `104 nM`, `120 nM`, `1100 nM`. **Deux ordres de grandeur, pour une fourchette de score d'amarrage de `1.5 kcal/mol`, et le seuil de verdict a `100 nM` qui tombe au milieu du nuage.** Le classement ne separe pas la molecule a `9 nM` de celle a `1100 nM` : seule la mesure le fait, et elle n'existe que pour onze des 26.

**Une reserve supplementaire propre a cette molecule.** Les deux phenols en meta l'un de l'autre sur un noyau indolique en font un **resorcinol**, motif redox-actif et sujet a l'oxydation en quinone. Pour un dosage de deshydrogenase suivi par l'apparition du NADH a 340 nm, c'est une source d'interference directe. Je signale que, contrairement au catechol, le resorcinol n'est pas un chelateur bidente et que le risque porte ici sur l'oxydation, pas sur la chelation.

`QED = 0.674`, 15 contacts de poche dont 2 polaires.

**Contexte mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) contre 28/132 (21 %) ailleurs — rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*