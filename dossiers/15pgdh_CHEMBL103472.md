# Audit IA — `CHEMBL103472` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL103472`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1ccc(CC2CCN(CCOc3ccc(O)cc3)CC2)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.086 kcal/mol`** (conformations : `-10.432` / `-9.74` kcal/mol)
- Dispersion inter-conformations : `0.692 kcal/mol`
- Nouveaute : Tanimoto max `0.3182` · QED `0.8701`
- Contacts de poche : `17` dont `2` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 325.45` · `AlogP = 4.03` · `QED = 0.87` · `PSA = 32.70` · `HBA/HBD = 3/1` · `RotB = 6` · violations Ro5 : `0`

## 3. Bioactivites annotees — 6 mesures ChEMBL, 4 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Glutamate NMDA receptor; Grin1/Grin2b | Rattus norvegicus | `IC50` | **`28 nM`** |
| Adrenergic receptor alpha-1 | Rattus norvegicus | `IC50` | **`1800 nM`** |
| Glutamate NMDA receptor; Grin1/Grin2a | Rattus norvegicus | `IC50` | **`100000 nM`** |
| Glutamate NMDA receptor; Grin1/Grin2c | Rattus norvegicus | `IC50` | **`100000 nM`** |

> Hors-cible le plus puissant : **Glutamate NMDA receptor; Grin1/Grin2b a `28 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL103472` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : antagoniste NMDA NR2B a `28 nM`, avec une selectivite de sous-unite de 3 571.**

| Sous-unite | Valeur |
|---|---|
| `NR1A/2B` | **`IC50 = 28 nM`** |
| `NR1A/2A` | `IC50 = 100000 nM` |
| `NR1A/2C` | `IC50 = 100000 nM` |
| Adrenergique alpha-1 | `IC50 = 1800 nM` |

**C'est l'un des rares candidats de ce vivier ou les trois sous-unites ont ete mesurees**, et le resultat est sans ambiguite : facteur **3 571** entre NR2B et les deux autres. Un antagoniste NR2B selectif caracterise, `28 nM`, soit 3.6 fois sous le seuil du projet.

Structure : 4-(4-methylbenzyl)piperidine reliee par un bras ethoxy a un phenol. C'est le pharmacophore de l'ifenprodil — j'ai verifie la parente plutot que de la supposer : la similarite Morgan avec l'ifenprodil est de `0.386`, avec l'eliprodil de `0.231` et le traxoprodil de `0.250`. **Ce n'est donc aucun de ces trois medicaments, mais un analogue du meme pharmacophore** : phenol, chaine de deux atomes, azote basique, benzylpiperidine.

**Le candidat affiche `QED = 0.870`, l'un des meilleurs du vivier, et `max_tanimoto = 0.3182`.** C'est, une fois de plus, la configuration la plus frequente de ce jeu : descripteurs excellents, pharmacologie centrale nanomolaire. Le vivier compte 26 porteurs du fragment 4-benzylpiperidine (14 % des 183) ; les valeurs NR2B mesurees parmi eux vont de `9 nM` a `1100 nM`, sur une fourchette de score d'amarrage de `1.5 kcal/mol`.

**Contexte mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) contre 28/132 (21 %) ailleurs — rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*