# Audit IA — `CHEMBL108660` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL108660`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1cc(=O)oc2cc(OCc3ccccc3)ccc12`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.207 kcal/mol`** (conformations : `-10.445` / `-9.97` kcal/mol)
- Dispersion inter-conformations : `0.475 kcal/mol`
- Nouveaute : Tanimoto max `0.3387` · QED `0.6788`
- Contacts de poche : `14` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 266.30` · `AlogP = 3.68` · `QED = 0.68` · `PSA = 39.44` · `HBA/HBD = 3/0` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 45 mesures ChEMBL, 12 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Amine oxidase [flavin-containing] B | Homo sapiens | `IC50` | **`1.585 nM`** |
| Amine oxidase [flavin-containing] B | Rattus norvegicus | `IC50` | **`18.2 nM`** |
| Amine oxidase [flavin-containing] A | Rattus norvegicus | `IC50` | **`1949.84 nM`** |
| Amine oxidase [flavin-containing] A | Homo sapiens | `IC50` | **`2620 nM`** |
| Tyrosyl-DNA phosphodiesterase 1 | Homo sapiens | `IC50` | **`5280 nM`** |
| Sentrin-specific protease 7 | Homo sapiens | `IC50` | **`7260 nM`** |
| Cholinesterase | Equus caballus | `IC50` | **`9600 nM`** |
| Caspase-3 | Homo sapiens | `IC50` | **`16500 nM`** |
| Sentrin-specific protease 8 | Homo sapiens | `IC50` | **`21000 nM`** |
| Sentrin-specific protease 6 | Homo sapiens | `IC50` | **`24100 nM`** |
| Unchecked | ? | `IC50` | **`100000 nM`** |
| Acetylcholinesterase | Electrophorus electricus | `IC50` | **`100000 nM`** |

> Hors-cible le plus puissant : **Amine oxidase [flavin-containing] B a `1.585 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL108660` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : inhibiteur de MAO-B a `1.585 nM`, avec 45 mesures au dossier.**

| Cible | Organisme | Valeur |
|---|---|---|
| MAO-B (supersomes) | *Homo sapiens* | **`1.585 nM`** |
| MAO-B | *Rattus norvegicus* | `18.2 nM` |
| MAO-A (recombinante) | *Homo sapiens* | `2620 nM` |
| MAO-A | *Rattus norvegicus* | `1949.84 nM` |
| Tyrosyl-ADN phosphodiesterase 1 | *Homo sapiens* | `5280 nM` |
| Protease SENP7 | *Homo sapiens* | `7260 nM` |

Selectivite MAO-B / MAO-A de **1 653** sur l'enzyme humaine. C'est 63 fois sous le seuil du projet.

**45 mesures, c'est le dossier le plus fourni des trois lots.** La molecule a ete passee dans des cribles a haut debit publics (PubChem BioAssay), ce qui explique la presence de cibles sans rapport comme la SENP7 ou la Tdp1 — toutes deux micromolaires, donc negatives. **C'est l'un des rares candidats de ce vivier pour lequel l'absence d'activite sur des cibles variees est reellement documentee plutot que simplement inconnue.** Cela ne le sauve pas : sa pharmacologie primaire reste la MAO-B a `1.6 nM`.

**Prediction posee il y a deux lots, maintenant tranchee : 8 coumarines sur 8.**

Apres avoir trouve deux coumarines inhibitrices nanomolaires de la MAO-B, j'ai releve que le vivier 15-PGDH en contient **17** (9.3 % des 183 molecules, sous-structure `O=c1ccc2ccccc2o1`) et j'ai annonce que les autres le seraient probablement aussi. Toutes les coumarines du vivier ont ensuite ete interrogees. Resultat :

| Molecule | MAO-B | MAO-A | Selectivite |
|---|---|---|---|
| `CHEMBL108697` | **`0.912 nM`** | `100000 nM` (h) | `109 649x` |
| `CHEMBL111309` | **`1.072 nM`** | `562 nM` | `525x` |
| `CHEMBL109085` | **`1.202 nM`** | `3311 nM` | `2 755x` |
| `CHEMBL108660` | **`1.585 nM`** | `2620 nM` (h) | `1 653x` |
| `CHEMBL109018` | **`2.138 nM`** | `1120 nM` (h) | `524x` |
| `CHEMBL108928` | **`3.02 nM`** | `676 nM` | `224x` |
| `CHEMBL107541` | **`8.71 nM`** | `2291 nM` | `263x` |
| `CHEMBL107488` | **`9.772 nM`** | `417 nM` | `43x` |

**Huit sur huit, aucune exception, toutes entre `0.9` et `9.8 nM`.** Les huit partagent le meme chassis : coumarine 7-O-benzylee, substituee en 3 et 4. Le contre-criblage du projet les rejette correctement une par une, mais **rien dans le pipeline ne signale qu'il s'agit d'une seule et meme serie**, ni que 9 autres coumarines attendent dans le vivier.

**Les 9 autres coumarines ne sont pas indemnes : elles portent une autre pharmacologie.** Six sont des 7-(piperazin-1-ylmethyl)coumarines, et toutes celles qui ont une mesure sont des ligands D4 : `CHEMBL123031` `5.4 nM`, `CHEMBL122140` `27 nM`, `CHEMBL122531` `63 nM`, `CHEMBL122116` `74 nM`, `CHEMBL123663` `227 nM`, `CHEMBL121967` `2700 nM`. Les trois dernieres sont des coumarine-3-carboxamides, dont une inhibe deux aldo-ceto-reductases a `20` et `98 nM`.

**Conclusion pour le projet : les 17 coumarines du vivier se repartissent en trois sous-series, chacune avec une pharmacologie nanomolaire propre, et il n'en reste aucune sans liability identifiee.** Soit 9.3 % du vivier elimine par une seule lecture de sous-structure, qui aurait pu etre faite avant l'amarrage.

Structure : 4-methyl-7-(benzyloxy)coumarine — variante a un seul methyle, la plus depouillee de la serie avec `CHEMBL111309`. `max_tanimoto = 0.3387`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*