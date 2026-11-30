# Audit IA — `CHEMBL123663` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL123663`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `CC(C)(C)c1ccc(N2CCN(Cc3ccc4ccc(=O)oc4c3)CC2)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.221 kcal/mol`** (conformations : `-11.684` / `-8.759` kcal/mol)
- Dispersion inter-conformations : `2.925 kcal/mol`
- Nouveaute : Tanimoto max `0.2754` · QED `0.6345`
- Contacts de poche : `11` dont `1` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 376.50` · `AlogP = 4.41` · `QED = 0.63` · `PSA = 36.69` · `HBA/HBD = 4/0` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| D(4) dopamine receptor | Homo sapiens | `Ki` | **`227 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est D(4) dopamine receptor a `227 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL123663` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Deux problemes distincts, et le second concerne le score lui-meme.**

**1. La pharmacologie.** Unique mesure : `Ki = 227 nM` sur le recepteur D4.2 humain clone. Au-dessus du seuil de `100 nM`, donc `propre` pour le filtre. Mais la molecule est une **7-(piperazin-1-ylmethyl)coumarine**, l'une des six du vivier, et les cinq autres sont mesurees a `5.4`, `27`, `63`, `74` et `2700 nM` sur D4. Avec quatre valeurs sur six sous le seuil, la sous-serie entiere est une serie D4. Sa valeur de `227 nM` la place au-dessus, mais dans une serie ou le seul changement d'un substituant aryle fait varier la puissance d'un facteur 500.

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

**2. Le score d'amarrage de ce candidat n'a pas de sens.** Les deux conformations du recepteur donnent `-11.684` et `-8.759 kcal/mol`. L'ecart est de **`2.925 kcal/mol`** — le plus grand que j'aie rencontre en 120 audits, et l'equivalent d'un facteur **140** sur une constante d'affinite a temperature ambiante. Le consensus publie, `-10.221 kcal/mol`, est la moyenne de ces deux valeurs.

**Une moyenne entre deux resultats aussi discordants ne mesure rien.** Sur la premiere conformation ce candidat serait le mieux classe du vivier ; sur la seconde il serait tres en deca du seuil de perle. Le pipeline ne distingue pas ce cas d'un consensus entre deux valeurs concordantes, alors que l'interpretation est radicalement differente.

**Recommandation concrete, et c'est la plus facile a appliquer de toutes celles que j'ai formulees : publier la dispersion inter-conformations a cote du consensus, et ecarter ou re-amarrer tout candidat dont la dispersion depasse un seuil (`1 kcal/mol` serait deja permissif).** La donnee est deja calculee : les deux valeurs figurent dans `data.json`. Il ne manque que la soustraction. Je signale, je ne corrige pas.

**Donnees requises : panel aminergique D2/D3/D4, MAO-A/MAO-B, et un re-amarrage sur un plus grand nombre de conformations.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*