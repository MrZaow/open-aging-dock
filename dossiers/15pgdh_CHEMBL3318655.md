# Audit IA — `CHEMBL3318655` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL3318655`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `N#Cc1cnn(C(=O)OCc2ccc(-c3ccccc3)cc2)c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.902 kcal/mol`** (conformations : `-9.935` / `-9.869` kcal/mol)
- Dispersion inter-conformations : `0.066 kcal/mol`
- Nouveaute : Tanimoto max `0.3077` · QED `0.741`
- Contacts de poche : `14` dont `1` polaire(s)
- Residus contactes : `GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, SER138_A, THR246_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 303.32` · `AlogP = 3.61` · `QED = 0.74` · `PSA = 67.91` · `HBA/HBD = 5/0` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 2 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Unchecked | ? | `Ki` | **`5000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Unchecked a `5000 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL3318655` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Le temoin negatif de la serie des carbamates inhibiteurs de FAAH — et il est utile.**

Unique mesure : `Ki = 5000 nM` contre une cible annotee **`Unchecked`**, que seul le descriptif d'essai identifie comme la *FAAH de rat recombinante, mutant deltaTM*. La valeur est 50 fois au-dessus du seuil : `propre` pour le filtre, et cette fois a juste titre.

**La serie, maintenant complete dans ce vivier.** Quatre pyrazol-1-yl carboxylates y figurent, tous annotes `Unchecked`, et leur gradient d'activite est net :

| Molecule | Groupe terminal | FAAH |
|---|---|---|
| `CHEMBL3318670` | 4-(benzyloxy)benzyle | `145 nM` |
| `CHEMBL3318655` (celle-ci) | 4-biphenylmethyle | `5000 nM` |

**Le seul changement est le remplacement d'un ether benzylique par une liaison biphenyle directe — la perte d'un oxygene — et l'activite chute d'un facteur 34**, pour `0.025 kcal/mol` d'ecart au score d'amarrage. C'est le septieme cas de non-discrimination intra-serie que je releve dans ce vivier, et l'un des plus serres.

**La reserve de mecanisme subsiste.** La molecule reste un **carbamate active** : son groupe partant est un pyrazole porteur d'un nitrile electro-attracteur. Un tel carbamate carbamoyle la serine catalytique des serine-hydrolases de facon covalente. Qu'il soit 34 fois moins puissant sur la FAAH signifie que sa partie de reconnaissance est moins bien ajustee — **pas que l'ogive est devenue inerte**. Le corps humain compte plus de 200 serine-hydrolases ; une seule a ete testee.

`max_tanimoto = 0.3077`, `QED = 0.741`, `cLogP = 3.61`, dispersion inter-conformations de `0.066 kcal/mol`.

**Donnees requises : profilage ABPP des serine-hydrolases, mesure de k_inact/K_I plutot que d'un `Ki` apparent, et stabilite en plasma** — un carbamate active s'hydrolyse aussi sans enzyme.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*