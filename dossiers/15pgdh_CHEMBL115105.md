# Audit IA — `CHEMBL115105` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL115105`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `OC1CCN(CCOc2ccc(Cc3ccccc3)cc2)C1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.871 kcal/mol`** (conformations : `-9.877` / `-9.865` kcal/mol)
- Dispersion inter-conformations : `0.012 kcal/mol`
- Nouveaute : Tanimoto max `0.3016` · QED `0.8897`
- Contacts de poche : `14` dont `2` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, NAD302_A, PHE185_A, SER138_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 297.40` · `AlogP = 2.72` · `QED = 0.89` · `PSA = 32.70` · `HBA/HBD = 3/1` · `RotB = 6` · violations Ro5 : `0`

## 3. Bioactivites annotees — 4 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Leukotriene A-4 hydrolase | Homo sapiens | `IC50` | **`30 nM`** |
| Homo sapiens | Homo sapiens | `IC50` | **`190 nM`** |

> Hors-cible le plus puissant : **Leukotriene A-4 hydrolase a `30 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL115105` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : inhibiteur de la LTA4 hydrolase a `30 nM` — le plus puissant des quatre de cette serie dans le vivier.**

| Cible | Valeur |
|---|---|
| Leucotriene A4 hydrolase (recombinante humaine) | **`IC50 = 30 nM`** |
| Production de LTB4, sang total humain | `IC50 = 190 nM` |

`30 nM` est **3.3 fois** sous le seuil de `100 nM`, et la confirmation en sang total a `190 nM` etablit une activite effective en milieu physiologique — caracteristique rare dans ce vivier.

**La serie est maintenant complete et sa relation structure-activite est nette.** Quatre molecules du vivier partagent le chassis 4-benzylphenol O-alkyle par une chaine ethylenique portant une amine cyclique :

| Molecule | Amine | LTA4H | Sang total | Score |
|---|---|---|---|---|
| `CHEMBL115105` (celle-ci) | 3-hydroxypyrrolidine | **`30 nM`** | `190 nM` | `-9.871` |
| `CHEMBL112522` | piperidine | `55 nM` | `170 nM` | `-10.418` |
| `CHEMBL115074` | piperidine-4-carboxamide | `130 nM` | `640 nM` | `-9.926` |
| `CHEMBL114654` | acide piperidine-4-carboxylique | `280 nM` | `290 nM` | `-10.058` |

**Le classement d'amarrage place la molecule la plus puissante en derniere position des quatre.** L'ordre est inverse, sur une fourchette de `0.55 kcal/mol` pour un facteur 9 d'activite reelle.

**Pourquoi le rejet, au-dela du seuil.** La LTA4 hydrolase appartient a la cascade des eicosanoides, comme la cible. Un inhibiteur de LTA4H est anti-inflammatoire demontre in vivo : teste dans un modele d'inflammation ou de regeneration, ce compose donnerait un signal positif **entierement attribuable a la voie des leucotrienes**. C'est le confondant le plus serieux de ce vivier, et il est ici double d'une valeur sous le seuil.

**Je note que les descripteurs sont les meilleurs de tout le vivier pour cette serie** : `QED = 0.890`, `cLogP = 2.72`, `MW = 297.4`, `max_tanimoto = 0.3016`, dispersion inter-conformations de `0.012 kcal/mol`. Une molecule tres bien faite — pour la LTA4 hydrolase.

**Contexte mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) contre 28/132 (21 %) ailleurs — rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*