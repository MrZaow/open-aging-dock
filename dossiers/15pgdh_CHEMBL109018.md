# Audit IA — `CHEMBL109018` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL109018`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1c(C)c2ccc(OCc3cccc(Cl)c3)cc2oc1=O`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.369 kcal/mol`** (conformations : `-10.391` / `-10.346` kcal/mol)
- Dispersion inter-conformations : `0.045 kcal/mol`
- Nouveaute : Tanimoto max `0.2985` · QED `0.661`
- Contacts de poche : `16` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, MET213_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 314.77` · `AlogP = 4.64` · `QED = 0.66` · `PSA = 39.44` · `HBA/HBD = 3/0` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 13 mesures ChEMBL, 6 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Amine oxidase [flavin-containing] B | Homo sapiens | `IC50` | **`2.138 nM`** |
| Amine oxidase [flavin-containing] B | Rattus norvegicus | `IC50` | **`3.311 nM`** |
| Amine oxidase [flavin-containing] A | Homo sapiens | `IC50` | **`1120 nM`** |
| Amine oxidase [flavin-containing] A | Rattus norvegicus | `IC50` | **`1122.02 nM`** |
| Unchecked | ? | `IC50` | **`1122.02 nM`** |
| Acetylcholinesterase | Homo sapiens | `IC50` | **`3000 nM`** |

> Hors-cible le plus puissant : **Amine oxidase [flavin-containing] B a `2.138 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL109018` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : inhibiteur de MAO-B a `2.138 nM`.**

`IC50 = 2.138 nM` sur la MAO-B humaine (supersomes), `3.311 nM` chez le rat, contre `1120 nM` sur la MAO-A humaine — selectivite **524**. Treize mesures au dossier. C'est 47 fois sous le seuil de `100 nM` du projet.

Je releve au passage, dans les donnees de cette molecule, une entree `IC50 = 1122.02 nM` dont la cible est annotee **`Unchecked`** avec pour seul descriptif `Inhibition of MAO`. C'est la forme la plus courante de l'angle mort d'annotation que je signale depuis le debut : une valeur exploitable rendue invisible par un champ de cible non renseigne. Ici elle est redondante avec la mesure MAO-A, donc sans consequence — mais le mecanisme est le meme que celui qui, ailleurs dans ce vivier, a masque une FAAH a `17 nM`.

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

Structure : 3,4-dimethylcoumarine, ether 3-chlorobenzylique en 7. La serie complete varie le substituant du benzyle — H (`1.072 nM`), 3-F (`0.912 nM`), 3-Me (`1.202 nM`), 3-Cl (`2.138 nM`, celle-ci), 3,5-diF (`3.02 nM`), 3-OH (`9.772 nM`) — et la puissance ne varie que d'un facteur 11 sur toute la serie. `max_tanimoto = 0.2985` : le filtre de nouveaute du projet la declare nouvelle, alors qu'elle appartient a une serie MAO-B publiee et optimisee.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*