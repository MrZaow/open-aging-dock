# Audit IA — `CHEMBL107488` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL107488`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1c(C)c2ccc(OCc3cccc(O)c3)cc2oc1=O`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.143 kcal/mol`** (conformations : `-10.071` / `-10.215` kcal/mol)
- Dispersion inter-conformations : `0.144 kcal/mol`
- Nouveaute : Tanimoto max `0.3231` · QED `0.7487`
- Contacts de poche : `17` dont `1` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 296.32` · `AlogP = 3.69` · `QED = 0.75` · `PSA = 59.67` · `HBA/HBD = 4/1` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 6 mesures ChEMBL, 3 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Amine oxidase [flavin-containing] B | Rattus norvegicus | `IC50` | **`9.772 nM`** |
| Amine oxidase [flavin-containing] A | Rattus norvegicus | `IC50` | **`416.87 nM`** |
| Acetylcholinesterase | Homo sapiens | `IC50` | **`3000 nM`** |

> Hors-cible le plus puissant : **Amine oxidase [flavin-containing] B a `9.772 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL107488` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : inhibiteur de MAO-B a `9.772 nM` — le moins puissant des huit, et le plus instructif.**

`IC50 = 9.772 nM` sur la MAO-B de rat, `416.87 nM` sur la MAO-A — selectivite **43**, la plus faible de la serie. C'est encore 10 fois sous le seuil de `100 nM`.

**Ce que ce membre apprend sur la serie.** C'est le seul des huit a porter un **phenol libre** sur le benzyle (position 3). Par rapport a la tete de serie non substituee (`CHEMBL111309`, `1.072 nM`), l'ajout de cet hydroxyle divise la puissance par 9 et la selectivite par 12. La poche d'entree de la MAO-B est hydrophobe : y introduire un donneur de liaison hydrogene coute de l'affinite. **La relation structure-activite est coherente sur les huit molecules, ce qui confirme qu'il s'agit d'une serie optimisee et non d'une coincidence.**

Ce phenol libre ajoute par ailleurs un risque propre : les phenols sont des substrats de glucuronidation et de sulfatation rapides, et les coumarines hydroxylees sont des precurseurs connus de quinone-methides reactives.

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

`QED = 0.749`, le meilleur de la sous-serie MAO-B, et `max_tanimoto = 0.3231`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*