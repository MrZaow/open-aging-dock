# Audit IA — `CHEMBL107529` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL107529`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `c1ccc(CN2CCC(n3ccc(-c4cnco4)c3)CC2)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.846 kcal/mol`** (conformations : `-9.996` / `-9.697` kcal/mol)
- Dispersion inter-conformations : `0.299 kcal/mol`
- Nouveaute : Tanimoto max `0.209` · QED `0.7309`
- Contacts de poche : `15` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 307.40` · `AlogP = 3.98` · `QED = 0.73` · `PSA = 34.20` · `HBA/HBD = 4/0` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 5 mesures ChEMBL, 4 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| D(4) dopamine receptor | Homo sapiens | `Ki` | **`130 nM`** |
| D(2) dopamine receptor | Homo sapiens | `Ki` | **`3200 nM`** |
| D(3) dopamine receptor | Homo sapiens | `Ki` | **`6800 nM`** |
| D(1A) dopamine receptor | Bos taurus | `Ki` | **`39000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est D(4) dopamine receptor a `130 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL107529` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Ligand D4 a `130 nM` — au-dessus du seuil de 30 %, avec une vraie selectivite de sous-type mesuree.**

| Cible | Valeur |
|---|---|
| D4.4 humain | `Ki = 130 nM` |
| D2S humain | `Ki = 3200 nM` |
| D3 humain | `Ki = 6800 nM` |
| D1 bovin | `Ki = 39000 nM` |

Le filtre conclut `propre`. **C'est l'un des rares candidats du vivier ou les quatre sous-types dopaminergiques ont ete mesures**, et le resultat est net : selectivite D4 d'un facteur 25 sur D2, 52 sur D3, 300 sur D1. Ce n'est pas une liaison aminergique diffuse, c'est une reconnaissance D4 veritable, simplement moderee.

**Ce qui empeche un verdict favorable.** La molecule est une **N-benzylpiperidine** — le vivier en compte 10, et **les trois testees sur l'acetylcholinesterase y sont nanomolaires** (`3.6`, `13.2` et `28 nM`). Celle-ci n'a jamais ete testee sur l'AChE, ni sur sigma, ni sur hERG. Les quatre mesures dopaminergiques couvrent une seule famille de recepteurs.

**Un point favorable que je releve.** Le groupe terminal est un pyrrole substitue par un **oxazole** — un heterocycle a deux accepteurs, petit et peu lipophile. `cLogP = 3.98`, `MW = 307.4`, `QED = 0.731`, aucune alerte PAINS, dispersion inter-conformations de `0.299 kcal/mol`. C'est un profil physicochimique sain.

**Donnees requises : AChE, sigma-1, sigma-2, hERG, puis dosage 15-PGDH direct.** Tant qu'elles manquent, `propre` signifie ici `teste sur une seule famille`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*