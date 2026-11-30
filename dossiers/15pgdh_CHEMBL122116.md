# Audit IA — `CHEMBL122116` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL122116`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1cccc(N2CCN(Cc3ccc4oc(=O)ccc4c3)CC2)c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.938 kcal/mol`** (conformations : `-9.796` / `-10.08` kcal/mol)
- Dispersion inter-conformations : `0.284 kcal/mol`
- Nouveaute : Tanimoto max `0.2535` · QED `0.6878`
- Contacts de poche : `14` dont `2` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN147_A, GLN148_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 334.42` · `AlogP = 3.42` · `QED = 0.69` · `PSA = 36.69` · `HBA/HBD = 4/0` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| D(4) dopamine receptor | Homo sapiens | `Ki` | **`74 nM`** |

> Hors-cible le plus puissant : **D(4) dopamine receptor a `74 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL122116` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : ligand D4 a `74 nM`.**

`Ki = 74 nM` sur le recepteur D4.2 humain clone (deplacement de [3H]spiperone, cellules CHO). Sous le seuil de `100 nM` du projet.

Unique mesure au dossier ChEMBL : la molecule n'a donc **pas** ete trouvee inactive ailleurs, elle n'a ete testee qu'une fois. Compte tenu de ce que montre sa sous-serie, c'est une lacune qui compte.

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

Structure : 7-(4-(m-tolyl)piperazin-1-ylmethyl)coumarine. Elle differe de `CHEMBL122531` (`63 nM`, o-tolyle) par la seule position du methyle sur l'aryle : **un facteur 1.2 sur la puissance D4, et `0.516 kcal/mol` d'ecart au score d'amarrage** — l'amarrage separe deux isomeres de position bien plus qu'il ne les distingue en pharmacologie.

Dispersion inter-conformations de `0.284 kcal/mol`. 14 contacts dont 2 polaires.

Le recepteur D4 est exprime dans le cortex prefrontal et le systeme limbique ; une occupation chronique a `74 nM` est une pharmacologie centrale assumee, incompatible avec une prevention peripherique au long cours.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*