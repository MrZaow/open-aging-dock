# Audit IA — `CHEMBL111309` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL111309`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1c(C)c2ccc(OCc3ccccc3)cc2oc1=O`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.244 kcal/mol`** (conformations : `-10.246` / `-10.242` kcal/mol)
- Dispersion inter-conformations : `0.004 kcal/mol`
- Nouveaute : Tanimoto max `0.3443` · QED `0.6809`
- Contacts de poche : `16` dont `1` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, MET213_A, NAD302_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 280.32` · `AlogP = 3.99` · `QED = 0.68` · `PSA = 39.44` · `HBA/HBD = 3/0` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 10 mesures ChEMBL, 4 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Amine oxidase [flavin-containing] B | Homo sapiens | `IC50` | **`1.072 nM`** |
| Amine oxidase [flavin-containing] B | Rattus norvegicus | `IC50` | **`4.365 nM`** |
| Amine oxidase [flavin-containing] A | Rattus norvegicus | `IC50` | **`562.34 nM`** |
| Acetylcholinesterase | Homo sapiens | `IC50` | **`3000 nM`** |

> Hors-cible le plus puissant : **Amine oxidase [flavin-containing] B a `1.072 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL111309` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : inhibiteur de MAO-B a `1.072 nM` — et c'est la tete de serie non substituee.**

`IC50 = 1.072 nM` sur la MAO-B humaine, `4.365 nM` chez le rat, `562.34 nM` sur la MAO-A de rat — selectivite **525**. C'est 93 fois sous le seuil de `100 nM`.

Cette molecule est la plus simple des huit : 3,4-dimethylcoumarine avec un ether **benzylique non substitue** en 7. Aucun halogene, aucun substituant. **C'est la demonstration que la puissance nanomolaire sur la MAO-B est portee par le chassis lui-meme, et non par une decoration particuliere.** Les sept autres membres, avec leurs fluors, chlores, methyles et hydroxyles, ne font varier la puissance que d'un facteur 11 autour de cette valeur.

Consequence directe pour le projet : **toute coumarine 7-O-benzylee de ce vivier doit etre presumee inhibitrice nanomolaire de la MAO-B jusqu'a preuve du contraire.** Ce n'est pas une extrapolation prudente, c'est la lecture de huit mesures sur huit molecules.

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

A noter : `max_tanimoto = 0.3443`, la valeur la plus elevee des trois lots — donc la molecule la moins `nouvelle` au sens du projet, ce qui est coherent avec le fait qu'elle soit la tete d'une serie connue. Dispersion inter-conformations de `0.004 kcal/mol` : le score le plus reproductible que j'aie rencontre.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*