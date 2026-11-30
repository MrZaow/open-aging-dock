# Audit IA — `CHEMBL114654` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL114654`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(O)C1CCN(CCOc2ccc(Cc3ccccc3)cc2)CC1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.058 kcal/mol`** (conformations : `-10.09` / `-10.027` kcal/mol)
- Dispersion inter-conformations : `0.063 kcal/mol`
- Nouveaute : Tanimoto max `0.3231` · QED `0.8393`
- Contacts de poche : `17` dont `6` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 339.44` · `AlogP = 3.45` · `QED = 0.84` · `PSA = 49.77` · `HBA/HBD = 3/1` · `RotB = 7` · violations Ro5 : `0`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Leukotriene A-4 hydrolase | Homo sapiens | `IC50` | **`280 nM`** |
| Homo sapiens | Homo sapiens | `IC50` | **`290 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Leukotriene A-4 hydrolase a `280 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL114654` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Deuxieme inhibiteur de la LTA4 hydrolase du vivier, confirme en sang total.**

| Cible | Valeur |
|---|---|
| Leucotriene A4 hydrolase (recombinante humaine) | `IC50 = 280 nM` |
| Production de LTB4, sang total humain | `IC50 = 290 nM` |

Les deux valeurs sont au-dessus du seuil de `100 nM` : le filtre conclut `propre`. **Mais la concordance entre l'essai enzymatique et l'essai en sang total — `280` contre `290 nM` — etablit que l'inhibition est effective en milieu physiologique.** C'est une caracteristique rare dans ce vivier et elle change la lecture : il ne s'agit pas d'une affinite theorique mais d'un effet demontre sur du sang humain.

**La serie est maintenant etablie.** `CHEMBL112522`, audite dans un lot precedent, est a `55 nM` sur la LTA4H et `170 nM` en sang total. Les deux molecules partagent le meme chassis : un 4-benzylphenol O-alkyle par une chaine ethylenique portant une piperidine. Celle-ci remplace la piperidine simple par un acide piperidine-4-carboxylique — ce qui divise la puissance par 5.

**Quatrieme enzyme de la cascade des eicosanoides touchee dans ce vivier**, apres la 5-lipoxygenase (quatre composes, `24` a `7200 nM`), la LTA4 hydrolase et les aldo-ceto-reductases AKR1B1/AKR1B10 (`98` et `20 nM`). Cette convergence a deux lectures : elle suggere que la poche modelisee se comporte reellement comme un tunnel a lipide — ce qui est encourageant — et elle constitue le confondant le plus serieux pour tout essai in vivo d'inflammation, puisqu'un inhibiteur de LTA4H donnerait un resultat positif sans que la 15-PGDH soit en cause.

**Elements favorables, et ils sont reels.** `QED = 0.839` ; **6 contacts polaires sur 17**, l'un des meilleurs rapports de tout le vivier ; un acide carboxylique libre, tete de reconnaissance plausible pour une enzyme dont le substrat est un acide gras ; dispersion inter-conformations de `0.063 kcal/mol`, donc un score tres reproductible ; `cLogP = 3.45`.

**Verdict `UNCERTAIN` et non `REJECTED`.** La valeur est au-dessus du seuil, le risque est un confondant experimental plutot qu'une toxicite, et le profil de reconnaissance est l'un des plus coherents du vivier. **Donnees requises : dosage 15-PGDH direct, et contre-crible LTA4H systematique sur tous les benzylphenols du vivier avant tout passage in vivo.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*