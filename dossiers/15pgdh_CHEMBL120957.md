# Audit IA — `CHEMBL120957` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL120957`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1ccc(C(=O)NC(CC2CCN(Cc3ccc(C)c(C)c3)CC2)C(C)C)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.84 kcal/mol`** (conformations : `-9.853` / `-9.828` kcal/mol)
- Dispersion inter-conformations : `0.025 kcal/mol`
- Nouveaute : Tanimoto max `0.2267` · QED `0.6425`
- Contacts de poche : `20` dont `1` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 406.61` · `AlogP = 5.67` · `QED = 0.64` · `PSA = 32.34` · `HBA/HBD = 2/1` · `RotB = 7` · violations Ro5 : `1`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| C-C chemokine receptor type 3 | Homo sapiens | `IC50` | **`7800 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est C-C chemokine receptor type 3 a `7800 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL120957` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Une mesure, negative, et le plus grand nombre de contacts de poche du vivier — dont un seul polaire.**

Unique entree ChEMBL : `IC50 = 7800 nM` sur le recepteur de chimiokines CCR3 humain. Micromolaire, donc `propre` pour le filtre, et sur cette cible c'est exact.

**Ce que ce verdict ignore.** La molecule est une **N-benzylpiperidine** — le vivier en compte 10, et **les trois testees sur l'acetylcholinesterase y sont nanomolaires** (`3.6`, `13.2`, `28 nM`). Aucune de ces cibles, ni sigma, ni hERG, n'a ete testee ici. Une mesure CCR3 negative ne renseigne sur aucune d'elles.

**Alertes physicochimiques, et elles sont serieuses.** `cLogP = 5.67`, nettement au-dela de la limite de Lipinski ; `MW = 406.6` ; `QED = 0.643` ; une amine tertiaire basique. **Un compose a `cLogP` superieur a 5 portant une amine basique est le profil type du cation amphiphile** : accumulation lysosomiale, phospholipidose en administration chronique, et forte liaison aux proteines plasmatiques qui reduit la fraction libre disponible.

**Une observation sur le score, qui vaut au-dela de ce candidat.** Il affiche **20 contacts de poche — le maximum des 198 molecules du vivier — dont un seul polaire.** C'est l'illustration la plus nette du constat que je fais depuis le debut de ces audits : le nombre de contacts mesure l'enfouissement hydrophobe, pas la complementarite. Une molecule lourde et lipophile remplit mecaniquement une poche et accumule les contacts sans etablir une seule interaction specifique. **Pour une deshydrogenase a NAD+ dont la catalyse repose sur un reseau precis de liaisons hydrogene, 20 contacts dont un polaire est un argument contre la pose, pas pour elle.**

`max_tanimoto = 0.2267` ; dispersion inter-conformations de `0.025 kcal/mol`.

**Donnees requises : panel aminergique et AChE, hERG, liaison aux proteines plasmatiques, essai de phospholipidose, et dosage 15-PGDH direct.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*