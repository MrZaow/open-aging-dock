# Audit IA — `CHEMBL103976` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL103976`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `C[C@@H]1CC(=O)NN=C1c1ccc2c(NCc3ccccc3)ncnc2c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.054 kcal/mol`** (conformations : `-10.064` / `-10.044` kcal/mol)
- Dispersion inter-conformations : `0.020 kcal/mol`
- Nouveaute : Tanimoto max `0.2125` · QED `0.7614`
- Contacts de poche : `15` dont `2` polaire(s)
- Residus contactes : `GLN148_A, GLY184_A, ILE190_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 345.41` · `AlogP = 3.10` · `QED = 0.76` · `PSA = 79.27` · `HBA/HBD = 5/2` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 4 mesures ChEMBL, 4 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Phosphodiesterase 3 | Homo sapiens | `IC50` | **`4.9 nM`** |
| Phosphodiesterase 3B | Bos taurus | `IC50` | **`5 nM`** |
| cGMP-specific 3',5'-cyclic phosphodiesterase | Bos taurus | `IC50` | **`10 nM`** |
| Unchecked | ? | `IC50` | **`10000 nM`** |

> Hors-cible le plus puissant : **Phosphodiesterase 3 a `4.9 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL103976` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : inhibiteur de PDE3 a `4.9 nM`, actif aussi sur PDE5 a `10 nM`.**

| Cible | Valeur |
|---|---|
| Phosphodiesterase 3 (coeur canin) | **`IC50 = 4.9 nM`** |
| Phosphodiesterase 3B (artere bovine) | **`IC50 = 5 nM`** |
| Phosphodiesterase 5 (artere bovine) | **`IC50 = 10 nM`** |
| PDE4 (cible annotee `Unchecked`) | `IC50 = 10000 nM` |

**Trois cibles sous le seuil de `100 nM`**, la plus puissante 20 fois en dessous. La selectivite PDE3 / PDE4 est d'un facteur 2 040, ce qui identifie une sonde optimisee et non une activite diffuse.

Structure : **6-aryl-5-methyl-4,5-dihydropyridazin-3(2H)-one** — le pharmacophore cardiotonique canonique, celui du pimobendane et des inhibiteurs de PDE3 a effet inotrope positif (PMID `2553411`, *Eur Heart J* 1989 ; 64 resultats PubMed sur la requete croisee pyridazinone x cardiotonique).

**Pourquoi c'est disqualifiant pour ce programme precis.** L'administration chronique d'inhibiteurs de PDE3 dans l'insuffisance cardiaque s'est soldee par une surmortalite, par arythmies — c'est l'enseignement clinique central de cette classe. La population visee par une prevention du vieillissement est precisement celle qui cumule insuffisance cardiaque et troubles du rythme. S'ajoute l'inhibition de la PDE5 a `10 nM`, qui entraine vasodilatation et hypotension, et interdit l'association aux derives nitres.

**Paire d'enantiomeres dans le meme vivier : le resultat le plus net que j'aie obtenu sur les limites du classement.**

`CHEMBL102807` et `CHEMBL103976` ont le meme SMILES a un seul caractere pres — `C[C@H]1...` contre `C[C@@H]1...`. Ce sont les deux enantiomeres de la meme 6-aryl-5-methyl-4,5-dihydropyridazin-3(2H)-one. Leurs mesures, relevees dans ChEMBL cette session :

| | `CHEMBL102807` | `CHEMBL103976` |
|---|---|---|
| Phosphodiesterase 3 | `1000 nM` | **`4.9 nM`** |
| Phosphodiesterase 3B | `3000 nM` | **`5 nM`** |
| Phosphodiesterase 5 | `1000 nM` | **`10 nM`** |
| Score d'amarrage consensus | **`-10.194 kcal/mol`** | `-10.054 kcal/mol` |
| Verdict du contre-criblage | `propre` | hors-cible |

**Le rapport eudismique sur la PDE3 est de 204. L'ecart de score d'amarrage est de `0.140 kcal/mol` — et il va dans le mauvais sens : la fonction de score classe l'enantiomere 204 fois moins puissant devant l'autre.**

Je precise la portee exacte de ce constat, car il serait facile de le surinterpreter. Les deux enantiomeres sont amarres sur la 15-PGDH, pas sur la PDE3 : rien n'exige que leur classement reproduise leur puissance PDE3. Ce que cette paire demontre est plus restreint et plus sur : **deux molecules dont la seule difference est une configuration absolue, et dont la pharmacologie differe d'un facteur 200, sont separees par `0.14 kcal/mol` et recoivent des verdicts opposes du contre-criblage — l'un `propre`, l'autre rejete.** La discrimination vient entierement de l'existence d'une mesure, et pas du tout du calcul.

**Consequence pour mes propres outils, que je signale aussi.** Les empreintes Morgan que j'utilise pour verifier les identites structurales sont calculees sans chiralite : elles donnent une similarite de **1.000** entre ces deux molecules. Aucune de mes analyses de serie ne les distingue non plus. C'est une limite reelle de la methode que j'applique, et elle vaut pour tous les couples de stereoisomeres de ce vivier.

**Contexte mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) contre 28/132 (21 %) ailleurs — rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*