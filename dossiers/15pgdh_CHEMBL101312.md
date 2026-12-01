# Audit IA — `CHEMBL101312` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL101312`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(CCN1CCN(Cc2ccccc2)CC1)Nc1ccccc1F`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.755 kcal/mol`** (conformations : `-9.548` / `-9.961` kcal/mol)
- Dispersion inter-conformations : `0.413 kcal/mol`
- Nouveaute : Tanimoto max `0.197` · QED `0.8774`
- Contacts de poche : `17` dont `2` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN147_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 341.43` · `AlogP = 2.97` · `QED = 0.88` · `PSA = 35.58` · `HBA/HBD = 3/1` · `RotB = 6` · violations Ro5 : `0`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Histamine H1 receptor | Cavia porcellus | `IC50` | **`1318 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Histamine H1 receptor a `1318 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL101312` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**`QED = 0.877`, une seule mesure, et un chassis dont les congeneres du vivier sont actifs au nanomolaire.**

Unique mesure : `IC50 = 1318 nM` en antagonisme du recepteur H1 de l'histamine (ileon isole de cobaye). Micromolaire, donc `propre` pour le filtre.

**C'est le troisieme membre d'un trio que j'ai audite dans ce vivier**, tous testes sur H1 et sur rien d'autre :

| Molecule | Amine | Anilide | H1 |
|---|---|---|---|
| `CHEMBL101133` | 4-benzylpiperidine | 2-fluoroaniline | `832 nM` |
| `CHEMBL101790` | 4-benzylpiperidine | o-toluamide | `1071 nM` |
| `CHEMBL101312` (celle-ci) | **benzylpiperazine** | 2-fluoroaniline | `1318 nM` |

Le remplacement de la benzylpiperidine par une benzylpiperazine — l'ajout d'un azote — divise l'activite H1 par 1.6 et **abaisse le `cLogP` de `4.11` a `2.97`**, ce qui est favorable.

**Ce que le verdict `propre` ignore.** La benzylpiperazine est portee par 10 molecules du vivier, et celles qui ont ete mesurees sont nanomolaires sur D4 (`5.4`, `27`, `63`, `74 nM`). Plus largement, 50 molecules du vivier (27 %) portent un fragment aminergique privilegie, et parmi celles que j'ai auditees les valeurs mesurees vont de `0.36 nM` (D3) a `1100 nM` (NR2B), en passant par sigma-1 `2.6 nM`, l'acetylcholinesterase `3.6 nM` et sigma-2 `11 nM`. **Aucune de ces cibles n'a ete testee ici.** Une mesure H1 negative ne renseigne sur aucune d'elles — ce sont des familles sans parente.

**Elements favorables.** `QED = 0.877` ; `cLogP = 2.97`, parmi les plus bas des 218 molecules que j'ai auditees dans ce projet ; `MW = 341.4` ; **2 contacts polaires sur 17** ; aucune alerte PAINS ; dispersion inter-conformations de `0.413 kcal/mol`. L'amide secondaire offre un donneur engageable.

**Donnees requises : panel aminergique (D2, D4, sigma-1, sigma-2, 5-HT2A), AChE, hERG, puis dosage 15-PGDH direct.** Tant qu'elles manquent, `propre` signifie `teste une fois`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*