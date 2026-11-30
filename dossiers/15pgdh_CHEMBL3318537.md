# Audit IA — `CHEMBL3318537` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL3318537`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1ccc2nc(SC3=C(O)CC(c4ccccc4)CC3=O)[nH]c2c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.051 kcal/mol`** (conformations : `-10.169` / `-9.933` kcal/mol)
- Dispersion inter-conformations : `0.236 kcal/mol`
- Nouveaute : Tanimoto max `0.2561` · QED `0.7064`
- Contacts de poche : `14` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 350.44` · `AlogP = 4.88` · `QED = 0.71` · `PSA = 65.98` · `HBA/HBD = 4/2` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| L-lactate dehydrogenase A chain | Homo sapiens | `IC50` | **`100000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est L-lactate dehydrogenase A chain a `100000 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL3318537` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Meme sous-serie que `CHEMBL3318513`, meme unique mesure negative, et la meme reserve structurale — aggravee.**

Unique entree : `IC50 = 100000 nM` sur la lactate deshydrogenase A humaine. Negatif net sur une oxydoreductase a NAD+, donc un argument de selectivite reel pour une cible qui en est une aussi.

**Le chassis.** C'est un **2-(benzimidazol-2-ylthio)cyclohex-2-ene-1,3-dione**. Comme son congenere, il reunit un 1,3-dicetone enolisable — chelateur bidente de metaux et source frequente de touches non specifiques — et un vinyl-thioether conjugue, site d'echange de thiol. **Mais ici le groupe partant est un 2-mercaptobenzimidazole**, un thiol aromatique nettement plus acide qu'un benzylthiol, donc un bien meilleur groupe partant. L'echange avec le glutathion ou avec une cysteine de surface sera d'autant plus rapide.

Autrement dit, **cette molecule a de bonnes chances d'etre un agent de modification covalente non selectif deguise en inhibiteur reversible**, et un dosage enzymatique classique ne ferait pas la difference : il rendrait une `IC50` d'apparence normale.

**Ce que cela dit du pipeline.** Ni le contre-criblage par affinite, ni les catalogues PAINS et Brenk que j'ai appliques ne declenchent d'alerte sur ce motif — je l'ai verifie, la molecule ne porte aucune alerte PAINS. Le risque est identifiable **uniquement par lecture du mecanisme**, et il concerne au moins trois molecules du vivier (`CHEMBL3318511`, `CHEMBL3318513`, celle-ci).

Descripteurs : `QED = 0.706`, `cLogP = 4.88`, 14 contacts de poche dont **un seul polaire** — nettement moins bons que ceux de son congenere.

**Donnees requises, dans cet ordre : stabilite en presence de glutathion (5 mM), spectrometrie de masse de l'enzyme apres incubation pour rechercher un adduit covalent, puis seulement ensuite un dosage d'inhibition.** Tant que ces controles manquent, aucune valeur d'inhibition obtenue sur cette molecule ne serait interpretable.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*