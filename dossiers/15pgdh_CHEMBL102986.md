# Audit IA — `CHEMBL102986` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL102986`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1cn(C/C=C\CNC(=O)C(c2ccccc2)c2ccccc2)c(=O)[nH]c1=O`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.066 kcal/mol`** (conformations : `-10.446` / `-9.685` kcal/mol)
- Dispersion inter-conformations : `0.761 kcal/mol`
- Nouveaute : Tanimoto max `0.1867` · QED `0.6086`
- Contacts de poche : `18` dont `3` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, MET213_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 389.45` · `AlogP = 2.35` · `QED = 0.61` · `PSA = 83.96` · `HBA/HBD = 4/2` · `RotB = 7` · violations Ro5 : `0`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Thymidine kinase, cytosolic | Homo sapiens | `IC50` | **`27000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Thymidine kinase, cytosolic a `27000 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL102986` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Une seule mesure quantifiee, negative, sur une cible sans rapport avec le programme.**

`IC50 = 27000 nM` sur la thymidine kinase cytosolique humaine — 270 fois au-dessus du seuil. Trois mesures en tout. Le filtre conclut `propre` ; sur cette cible il a raison, mais une seule mesure negative ne constitue pas un profil.

**Ce que la structure indique.** La molecule est un **analogue nucleosidique acyclique** : une thymine N-alkylee par une chaine cis-butenyle portant un diphenylacetamide. Ce chassis est celui des antiviraux de type acyclovir, et il pose deux questions que la mesure disponible ne couvre pas.

1. **Les analogues de base pyrimidique sont substrats ou inhibiteurs de plusieurs enzymes du metabolisme des nucleotides** — thymidine kinase 1 et 2, thymidylate synthase, nucleoside phosphorylases, transporteurs ENT/CNT. Une seule a ete testee.
2. **La double liaison est de configuration cis**, ce qui fige la chaine dans une conformation precise. Les analogues nucleosidiques a chaine contrainte sont connus pour une toxicite mitochondriale par inhibition de la polymerase gamma, qui ne se manifeste qu'en exposition prolongee — exactement le regime d'un traitement preventif.

**Element favorable notable.** `cLogP = 2.35`, l'un des plus bas des 80 molecules que j'ai auditees ici, et **3 contacts polaires sur 18**. La thymine est un heterocycle plan riche en donneurs et accepteurs de liaison hydrogene ; pour une deshydrogenase a NAD+ dont la poche doit reconnaitre le nicotinamide, c'est une chimie de reconnaissance plus plausible que les amines lipophiles qui dominent le haut du classement. **Je signale que c'est une inference de topologie, pas une mesure.**

**Donnees requises : toxicite mitochondriale (ADN mitochondrial sur 14 jours), panel des enzymes du metabolisme des pyrimidines, et dosage 15-PGDH direct.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*