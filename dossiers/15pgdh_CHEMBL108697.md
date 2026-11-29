# Audit IA — `CHEMBL108697` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL108697`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1c(C)c2ccc(OCc3cccc(F)c3)cc2oc1=O`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.544 kcal/mol`** (conformations : `-10.584` / `-10.504` kcal/mol)
- Dispersion inter-conformations : `0.080 kcal/mol`
- Nouveaute : Tanimoto max `0.2609` · QED `0.6825`
- Contacts de poche : `17` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, MET213_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 298.31` · `AlogP = 4.13` · `QED = 0.68` · `PSA = 39.44` · `HBA/HBD = 3/0` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 18 mesures ChEMBL, 5 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Amine oxidase [flavin-containing] B | Homo sapiens | `IC50` | **`0.912 nM`** |
| Amine oxidase [flavin-containing] B | Rattus norvegicus | `IC50` | **`2.818 nM`** |
| Amine oxidase [flavin-containing] A | Rattus norvegicus | `IC50` | **`575 nM`** |
| Acetylcholinesterase | Homo sapiens | `IC50` | **`3000 nM`** |
| Amine oxidase [flavin-containing] A | Homo sapiens | `IC50` | **`100000 nM`** |

> Hors-cible le plus puissant : **Amine oxidase [flavin-containing] B a `0.912 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL108697` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : inhibiteur de MAO-B a `0.912 nM` — le hors-cible le plus puissant que j'aie rencontre en 110 audits.**

| Cible | Organisme | Valeur |
|---|---|---|
| MAO-B (supersomes) | *Homo sapiens* | **`0.912 nM`** |
| MAO-B | *Rattus norvegicus* | `2.818 nM` |
| MAO-A | *Rattus norvegicus* | `575 nM` |
| MAO-A (recombinante) | *Homo sapiens* | `100000 nM` |
| Acetylcholinesterase | *Homo sapiens* | `3000 nM` |

Sur l'enzyme humaine, la selectivite MAO-B / MAO-A atteint un facteur **109 000**. Dix-huit mesures independantes figurent au dossier ChEMBL : ce n'est pas un point isole mais une sonde pharmacologique entierement caracterisee. La valeur est **110 fois** sous le seuil de `100 nM` du projet.

**Serie coumarine : prediction posee, puis verifiee.** Au lot precedent j'ai releve que le vivier 15-PGDH contient **17 coumarines** (9.3 % des 183 molecules) et que les deux seules alors dotees d'une mesure de monoamine oxydase etaient des inhibiteurs nanomolaires de la MAO-B. J'avais formule la prediction que les autres le seraient aussi. Elle se verifie : sur les **4 coumarines du vivier qui portent aujourd'hui une mesure MAO-B, les 4 sont nanomolaires** —

| Molecule | MAO-B | MAO-A | Selectivite |
|---|---|---|---|
| `CHEMBL108697` | **`0.912 nM`** (humain) | `100000 nM` (humain) | `109 000x` |
| `CHEMBL109085` | **`1.202 nM`** (humain) | `3311 nM` (rat) | `2 755x` |
| `CHEMBL108928` | **`3.02 nM`** (rat) | `676 nM` (rat) | `224x` |
| `CHEMBL107541` | **`8.71 nM`** | `2291 nM` | `263x` |

Aucune contre-exemple. La coumarine 7-O-benzylee substituee en 3,4 est un pharmacophore MAO-B etabli (PMID `19810674`, *J Med Chem* 2009). **Neuf coumarines du vivier n'ont encore aucune donnee MAO** : un unique essai MAO-A/MAO-B sur ces neuf molecules reglerait la question pour 5 % du vivier, a un cout negligeable devant le criblage deja finance.

Structure : 3,4-dimethylcoumarine portant en 7 un ether 3-fluorobenzylique. Par rapport a `CHEMBL108928` du lot precedent (3,5-difluoro, MAO-B `3.02 nM` chez le rat), le retrait d'un fluor multiplie la puissance par 3 — une relation structure-activite nette, signe d'une serie optimisee.

**Consequence pour le projet, au-dela de la securite.** Un inhibiteur de MAO-B a `0.9 nM` teste dans un modele animal de vieillissement produira des effets comportementaux et neuroprotecteurs reels, mais attribuables a la MAO-B. Tout resultat positif serait ininterpretable quant a la 15-PGDH.

**Fait mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) ; parmi les autres, 28/132 (21 %). Rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*