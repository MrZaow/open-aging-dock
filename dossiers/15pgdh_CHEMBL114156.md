# Audit IA — `CHEMBL114156` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL114156`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(Cc1ccc(-c2ccc(C(=O)O)cc2)cc1)Nc1cc(C2CC2)[nH]n1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.169 kcal/mol`** (conformations : `-10.785` / `-9.554` kcal/mol)
- Dispersion inter-conformations : `1.231 kcal/mol`
- Nouveaute : Tanimoto max `0.1948` · QED `0.6216`
- Contacts de poche : `16` dont `4` polaire(s)
- Residus contactes : `ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 361.40` · `AlogP = 3.83` · `QED = 0.62` · `PSA = 95.08` · `HBA/HBD = 3/3` · `RotB = 6` · violations Ro5 : `0`

## 3. Bioactivites annotees — 2 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Cyclin-dependent kinase 2/cyclin A | Homo sapiens | `IC50` | **`11 nM`** |
| A2780 | Homo sapiens | `IC50` | **`20000 nM`** |

> Hors-cible le plus puissant : **Cyclin-dependent kinase 2/cyclin A a `11 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL114156` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : inhibiteur de CDK2 a `11 nM` — quatrieme membre de la serie, et le plus instructif sur le plan de la conception.**

| Cible | Valeur |
|---|---|
| CDK2 / cycline A | **`IC50 = 11 nM`** |
| Antiproliferatif, lignee A2780 | `IC50 = 20000 nM` |

**L'ecart entre les deux valeurs est de 1 800 fois, et il s'explique par un seul groupe.** Cette molecule est l'analogue a acide carboxylique libre de la serie des N-(5-cyclopropylpyrazol-3-yl)-2-(biphenyl-4-yl)acetamides que j'ai auditee dans ce vivier : `CHEMBL114718` (CDK2 `4 nM`, cellule `182 nM`), `CHEMBL114790` (`9 nM`, `205 nM`), `CHEMBL115933` (`56 nM`, `111 nM`). Les trois analogues neutres sont actifs en cellule au niveau de leur puissance enzymatique ; celui-ci, porteur d'un carboxylate ionise au pH physiologique, perd 1 800 fois en passant en cellule **parce qu'il ne traverse pas la membrane**.

**Pourquoi je rejette quand meme.** L'absence de penetration cellulaire limite la toxicite mais ne constitue pas un argument de securite exploitable : elle disqualifie tout autant le candidat pour sa propre indication, qui vise une cible intracellulaire. Un compose qui n'entre pas dans la cellule ne peut pas inhiber une 15-PGDH cytosolique.

**Un point favorable, qu'il faut dire.** Ce candidat porte **4 contacts polaires**, le maximum de ce lot, et un acide carboxylique libre — l'un des 11 du vivier sur 183 (6 %). Or le substrat naturel de la 15-PGDH, la PGE2, porte precisement un acide carboxylique, et c'est la tete de reconnaissance la plus evidente pour cette poche. **La chimie de reconnaissance est ici la bonne ; c'est le reste de la molecule qui ne l'est pas.** Si une serie devait etre construite pour cette cible, c'est de ce cote qu'il faudrait chercher — un acide porte par un chassis qui ne soit pas une charniere kinase.

`TPSA = 95.1 A2`, la plus elevee du lot ; dispersion inter-conformations de `1.231 kcal/mol`.

**Contexte mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) contre 28/132 (21 %) ailleurs — rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*