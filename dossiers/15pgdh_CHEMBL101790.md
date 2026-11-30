# Audit IA — `CHEMBL101790` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL101790`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1ccccc1C(=O)NCCN1CCC(Cc2ccccc2)CC1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.18 kcal/mol`** (conformations : `-10.531` / `-9.828` kcal/mol)
- Dispersion inter-conformations : `0.703 kcal/mol`
- Nouveaute : Tanimoto max `0.2133` · QED `0.8726`
- Contacts de poche : `17` dont `1` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 336.48` · `AlogP = 3.68` · `QED = 0.87` · `PSA = 32.34` · `HBA/HBD = 2/1` · `RotB = 6` · violations Ro5 : `0`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Histamine H1 receptor | Cavia porcellus | `IC50` | **`1071 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Histamine H1 receptor a `1071 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL101790` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**`QED = 0.873`, une seule mesure, et un chassis dont les congeneres du vivier sont tous actifs.**

Unique mesure : `IC50 = 1071 nM` en antagonisme du recepteur H1 de l'histamine (ileon isole de cobaye). Micromolaire, donc `propre` pour le filtre.

**Ce que ce verdict ignore.** La molecule est une **4-benzylpiperidine** reliee par un bras ethylenediamine a un o-toluamide. Le vivier compte 26 porteurs de ce fragment (14 % des 183), et parmi ceux que j'ai audites les valeurs mesurees s'etendent de `0.36 nM` (D3) a `1100 nM` (NR2B), en passant par sigma-1 `2.6 nM`, AChE `3.6 nM`, sigma-2 `11 nM` et NR2B `9 nM`. **Aucune de ces cibles n'a ete testee sur cette molecule-ci.** Une mesure H1 negative ne renseigne en rien sur sigma, NR2B, l'AChE ou les recepteurs dopaminergiques.

Le point est d'autant plus net que la molecule est **le meilleur `QED` du lot (`0.873`)** et affiche 17 contacts de poche — soit, sur les colonnes que le pipeline publie, un candidat tres attractif. Les colonnes qui trancheraient sont vides.

**Une remarque sur le mode de liaison propose.** 17 contacts dont **un seul polaire**, alors que la molecule porte un amide secondaire (donneur et accepteur) et une amine tertiaire. La pose retenue enfouit donc la molecule sans engager aucune de ses fonctions polaires — configuration peu vraisemblable pour une deshydrogenase dont la catalyse repose sur un reseau precis de liaisons hydrogene autour du NAD+. Je signale ce decalage comme un motif recurrent de ce vivier : sur les dix molecules de ce lot, **neuf n'ont qu'un ou deux contacts polaires**.

**Donnees requises : panel aminergique (sigma-1, sigma-2, D2, 5-HT2A), AChE, NR2B, et dosage 15-PGDH direct.** Tant qu'il manque, `propre` signifie `non teste`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*