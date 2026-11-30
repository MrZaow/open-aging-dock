# Audit IA — `CHEMBL102336` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL102336`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(O)c1cc(-c2ccc3ccccc3c2)ccc1O`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.069 kcal/mol`** (conformations : `-10.271` / `-9.867` kcal/mol)
- Dispersion inter-conformations : `0.404 kcal/mol`
- Nouveaute : Tanimoto max `0.2` · QED `0.7374`
- Contacts de poche : `9` dont `1` polaire(s)
- Residus contactes : `GLN148_A, GLY184_A, LEU139_A, PHE185_A, SER138_A, THR246_A, THR247_A, TYR217_A, VAL145_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 264.28` · `AlogP = 3.91` · `QED = 0.74` · `PSA = 57.53` · `HBA/HBD = 2/2` · `RotB = 2` · violations Ro5 : `0`

## 3. Bioactivites annotees — 2 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| 2-amino-3-carboxymuconate-6-semialdehyde decarboxylase | Homo sapiens | `IC50` | **`8830 nM`** |
| Tyrosine-protein kinase Lck | Homo sapiens | `IC50` | **`200000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est 2-amino-3-carboxymuconate-6-semialdehyde decarboxylase a `8830 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL102336` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Premier candidat de ce vivier dont le hors-cible annote va dans le meme sens que le projet.**

| Cible | Valeur |
|---|---|
| ACMSD (2-amino-3-carboxymuconate-6-semialdehyde decarboxylase) | `IC50 = 8830 nM` |
| Tyrosine kinase Lck | `IC50 = 200000 nM` |

Les deux valeurs sont micromolaires : `propre` pour le filtre, et sur le plan de la securite c'est exact.

**Mais l'identite de la premiere cible merite d'etre relevee.** L'ACMSD est l'enzyme qui detourne le flux de la voie de la kynurenine en aval du tryptophane. **Son inhibition augmente la biosynthese de novo du NAD+.** C'est une cible de longevite documentee, et elle se trouve en amont du cofacteur de la cible meme du projet : la 15-PGDH est une deshydrogenase **a NAD+**.

Autrement dit, un compose touchant les deux agirait sur la voie du PGE2 **et** sur la disponibilite du cofacteur qui l'alimente. Contrairement aux inhibiteurs de c-MET, de CDK2 ou de la 5-alpha-reductase que j'ai rejetes pour conflit mecanistique, **cet hors-cible-ci est coherent avec la finalite du programme, pas oppose**. A `8830 nM` l'effet serait negligeable, mais la direction est la bonne.

**C'est aussi une nouvelle instance de la convergence vers les sites a dinucleotide** que j'ai relevee a plusieurs reprises dans ce vivier : apres les aldo-ceto-reductases a NADPH, les tankyrases a NAD+ et les amine oxydases a FAD, voici une enzyme de la biosynthese du NAD+ lui-meme.

**Chimie de reconnaissance favorable.** La molecule est un acide 5-(naphtalen-2-yl)salicylique : elle porte **un acide carboxylique libre et un phenol en ortho**. Le substrat naturel de la 15-PGDH, la PGE2, porte un acide carboxylique et un hydroxyle secondaire. C'est l'une des 11 molecules a acide libre du vivier sur 183 (6 %), et l'une des rares dont la tete polaire ressemble a celle du substrat plutot qu'a une amine basique.

**Ce qui empeche un verdict favorable.** Deux mesures seulement ; `cLogP = 3.91` ; et surtout **9 contacts de poche, le minimum absolu des 80 molecules que j'ai auditees dans ce vivier, dont un seul polaire** — pour une molecule qui possede trois fonctions polaires. La pose retenue n'engage donc aucune des fonctions qui feraient l'interet de cette molecule.

**Donnees requises : dosage enzymatique direct sur la 15-PGDH recombinante, et un re-amarrage contraint sur le sous-site de reconnaissance du carboxylate du substrat.** C'est l'un des trois ou quatre candidats de ce vivier pour lesquels je recommanderais de depenser l'essai.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*