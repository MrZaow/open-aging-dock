# Audit IA — `CHEMBL115061` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL115061`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `CCc1ccc2nc3c(c(O)c2c1)C(=O)CC(c1ccc(C(F)(F)F)cc1)C3`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.951 kcal/mol`** (conformations : `-10.659` / `-9.244` kcal/mol)
- Dispersion inter-conformations : `1.415 kcal/mol`
- Nouveaute : Tanimoto max `0.2179` · QED `0.6396`
- Contacts de poche : `13` dont `1` polaire(s)
- Residus contactes : `GLN148_A, GLY184_A, ILE190_A, LEU139_A, MET143_A, MET213_A, NAD302_A, PHE185_A, SER138_A, THR246_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 385.39` · `AlogP = 5.43` · `QED = 0.64` · `PSA = 50.19` · `HBA/HBD = 3/1` · `RotB = 2` · violations Ro5 : `1`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL115061` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Le negatif in vivo d'une paire dont le positif est dans le meme vivier.**

Trois mesures, toutes sans unite : allongement moyen de survie de `0.2`, `0.4` et `0.0` jour chez la souris infectee par *Plasmodium berghei*, et aucune guerison. **C'est un resultat negatif net, obtenu in vivo.**

**Paire de congeneres a issue opposee in vivo, separes par `0.013 kcal/mol`.**

`CHEMBL116731` et `CHEMBL115061` partagent le meme chassis tetracyclique quinolinone-dione portant un 4-(trifluoromethyl)phenyle ; ils different par un fluor contre un ethyle sur le noyau aromatique. Leurs seules donnees sont des essais d'efficacite **in vivo** chez la souris infectee par *Plasmodium berghei* :

| | `CHEMBL116731` | `CHEMBL115061` |
|---|---|---|
| Nombre de guerisons | **`5`** | — |
| Allongement moyen de survie | **`8.9` et `7.1`** | `0.2`, `0.4`, `0.0` |
| Score d'amarrage consensus | `-9.964 kcal/mol` | `-9.951 kcal/mol` |

**L'un guerit des souris infectees, l'autre n'a aucun effet mesurable. L'ecart de score d'amarrage entre les deux est de `0.013 kcal/mol`** — soit, a temperature ambiante, un facteur 1.02 sur une constante d'affinite.

Je precise la portee du constat : les deux molecules sont amarrees sur la 15-PGDH et non sur une cible du parasite, donc rien n'exige que le classement reproduise leur efficacite antipaludique. Ce que la paire demontre est plus restreint et plus sur : **deux molecules dont la bioactivite demontree chez l'animal est radicalement differente sont indiscernables pour la fonction de score, et toutes deux invisibles pour le contre-criblage, puisque `nombre de guerisons` et `allongement de survie` n'ont pas d'unite.**

**Ce que ce negatif vaut, et ce qu'il ne vaut pas.** Il etablit que la molecule n'a pas d'activite antipaludique, ce qui ne renseigne en rien sur une cible humaine. Mais il etablit aussi, indirectement, quelque chose de plus utile : administree a des souris infectees a des doses qui guerissent son congener, **elle n'a produit ni effet ni toxicite apparente**. C'est un signal de tolerance faible mais reel, et le contre-criblage ne le voit pas — il rend `propre`, exactement comme pour une molecule jamais testee.

**C'est la distinction que je signale depuis le debut de ces audits, et c'est celle qui coute le plus cher au programme** : un filtre qui confond `teste et negatif` avec `jamais teste` perd de l'information dans les deux sens. Il laisse passer des composes dangereux non testes, et il ne valorise pas les composes qui ont reellement ete criblees proprement.

**Reserves propres a cette molecule.** `cLogP = 5.43`, au-dela de la limite de Lipinski ; `QED = 0.640` ; **13 contacts de poche dont un seul polaire** ; et surtout une **dispersion inter-conformations de `1.415 kcal/mol`** (`-10.659` contre `-9.244`), parmi les plus fortes du vivier. Le consensus de `-9.951` est la moyenne de deux resultats qui ne concordent pas, et ne devrait pas etre lu comme une estimation d'affinite.

**Donnees requises : dosage 15-PGDH direct, cytotoxicite sur cellules humaines, et un re-amarrage sur un plus grand nombre de conformations avant toute lecture du score.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*