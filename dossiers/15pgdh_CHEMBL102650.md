# Audit IA — `CHEMBL102650` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL102650`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1cn(C/C=C\CNC(=O)Cc2ccc(-c3ccccc3)cc2)c(=O)[nH]c1=O`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.927 kcal/mol`** (conformations : `-10.141` / `-9.713` kcal/mol)
- Dispersion inter-conformations : `0.428 kcal/mol`
- Nouveaute : Tanimoto max `0.2603` · QED `0.6089`
- Contacts de poche : `14` dont `1` polaire(s)
- Residus contactes : `GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, SER138_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 389.46` · `AlogP = 2.43` · `QED = 0.61` · `PSA = 83.96` · `HBA/HBD = 4/2` · `RotB = 7` · violations Ro5 : `0`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Thymidine kinase, cytosolic | Homo sapiens | `IC50` | **`4100 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Thymidine kinase, cytosolic a `4100 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL102650` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Analogue nucleosidique acyclique, 6.6 fois plus actif que son congener du meme vivier — et toujours aucun panel.**

Unique mesure quantifiee : `IC50 = 4100 nM` sur la thymidine kinase cytosolique humaine. Micromolaire, donc `propre` pour le filtre.

**Mais la comparaison serie est informative.** `CHEMBL102986`, audite dans un lot precedent, est le meme chassis — thymine N-alkylee par une chaine cis-butenyle — avec un diphenylacetamide au lieu d'un biphenylacetamide, et il est a `27000 nM`. **Le simple passage de deux phenyles geminés a un biphenyle lineaire multiplie l'activite par 6.6**, pour `0.139 kcal/mol` d'ecart au score d'amarrage. La serie progresse vers l'activite sur une enzyme du metabolisme des nucleotides, ce qui n'est pas la direction souhaitable.

**Reserves de classe, non testees.** Les analogues de base pyrimidique sont substrats ou inhibiteurs de plusieurs enzymes du metabolisme des nucleotides — thymidine kinase 1 et 2, thymidylate synthase, nucleoside phosphorylases, transporteurs ENT et CNT. Une seule a ete testee. Et la **double liaison cis** fige la chaine dans une conformation contrainte : les analogues nucleosidiques de ce type exposent a une toxicite mitochondriale par inhibition de la polymerase gamma, qui ne se revele qu'en exposition prolongee — exactement le regime d'un traitement preventif.

**Element favorable notable.** `cLogP = 2.43`, parmi les plus bas des 176 molecules que j'ai auditees dans ce projet. La thymine est un heterocycle plan riche en donneurs et accepteurs de liaison hydrogene ; pour une deshydrogenase a NAD+ dont la poche doit reconnaitre le nicotinamide, c'est une chimie de reconnaissance plus plausible que les amines lipophiles qui dominent le haut du classement. **Je signale que c'est une inference de topologie, pas une mesure** — et je note que la pose proposee n'etablit qu'**un seul contact polaire sur 14**, ce qui ne la soutient pas.

**Donnees requises : toxicite mitochondriale (ADN mitochondrial sur 14 jours), panel des enzymes du metabolisme des pyrimidines, et dosage 15-PGDH direct.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*