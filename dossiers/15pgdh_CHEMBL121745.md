# Audit IA — `CHEMBL121745` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL121745`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(OCC1CCCN(CCCc2ccccc2)C1)c1ccccc1F`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.771 kcal/mol`** (conformations : `-10.167` / `-9.374` kcal/mol)
- Dispersion inter-conformations : `0.793 kcal/mol`
- Nouveaute : Tanimoto max `0.2105` · QED `0.6926`
- Contacts de poche : `16` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 355.45` · `AlogP = 4.33` · `QED = 0.69` · `PSA = 29.54` · `HBA/HBD = 3/0` · `RotB = 7` · violations Ro5 : `0`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Neuronal acetylcholine receptor; alpha3/beta4 | Homo sapiens | `IC50` | **`5200 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Neuronal acetylcholine receptor; alpha3/beta4 a `5200 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL121745` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Une mesure negative, et un ester qui ne survivra probablement pas au plasma.**

Unique mesure : `IC50 = 5200 nM` sur le recepteur nicotinique neuronal alpha3-beta4 (secretion d'adrenaline stimulee). Micromolaire : `propre` pour le filtre.

**La reserve principale est pharmacocinetique, pas pharmacologique.** La molecule est un **ester de 2-fluorobenzoate** porte par un hydroxymethyl-piperidine. Les esters benzoiques d'alcools primaires sont des substrats rapides des **esterases plasmatiques et hepatiques** : la demi-vie en plasma humain de ce type de compose se compte souvent en minutes. L'espece amarree n'est donc pas celle qui circulera, et les produits d'hydrolyse — acide 2-fluorobenzoique et 1-(3-phenylpropyl)piperidin-3-yl-methanol — ont leur propre pharmacologie, non caracterisee.

**C'est la troisieme fois dans ce vivier que je releve une question de stabilite chimique plutot que d'affinite**, apres le N,O-acetal de `CHEMBL96620` (liberation de formaldehyde) et l'imine exocyclique de `CHEMBL96138`. **Aucun des trois ne declenche d'alerte PAINS ou Brenk, et aucun n'est detectable par un seuil d'affinite.** La question posee est `ce compose existe-t-il encore au moment du dosage ?`, et rien dans le pipeline ne la pose.

**Reserve pharmacologique secondaire.** La partie amine est une **3-phenylpropylpiperidine**, c'est-a-dire un azote basique flanque de deux regions hydrophobes — le pharmacophore aminergique generique. Le vivier compte 50 molecules porteuses d'un tel fragment, actives de `0.36 nM` a `1100 nM` sur sigma, NR2B, l'AChE et les recepteurs dopaminergiques. Aucune de ces cibles n'a ete testee ici ; la seule mesure porte sur un recepteur nicotinique.

`cLogP = 4.33`, `QED = 0.693`, 16 contacts de poche dont **un seul polaire**, dispersion inter-conformations de `0.793 kcal/mol`.

**Donnees requises : stabilite en plasma humain (LC-MS a 0, 15, 60 min), panel aminergique de base, et dosage 15-PGDH direct — ce dernier en tampon sans serum, faute de quoi l'ester sera hydrolyse pendant la mesure.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*