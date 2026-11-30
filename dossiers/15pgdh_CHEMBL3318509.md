# Audit IA — `CHEMBL3318509` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL3318509`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C1CC(c2ccccc2)CC(O)=C1SCc1ccccc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.819 kcal/mol`** (conformations : `-10.273` / `-9.365` kcal/mol)
- Dispersion inter-conformations : `0.908 kcal/mol`
- Nouveaute : Tanimoto max `0.2121` · QED `0.878`
- Contacts de poche : `14` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, PRO183_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 310.42` · `AlogP = 4.84` · `QED = 0.88` · `PSA = 37.30` · `HBA/HBD = 3/1` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| L-lactate dehydrogenase A chain | Homo sapiens | `IC50` | **`100000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est L-lactate dehydrogenase A chain a `100000 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL3318509` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Troisieme membre de la sous-serie des cyclohexene-1,3-diones : meme negatif utile sur la LDHA, meme reserve covalente.**

Unique mesure : `IC50 = 100000 nM` sur la **lactate deshydrogenase A** humaine recombinante. Negatif net.

**Ce negatif particulier compte.** La LDHA, comme la 15-PGDH, est une oxydoreductase **a NAD+** a repliement de Rossmann. J'ai constate a de nombreuses reprises dans ce vivier une convergence vers les enzymes a cofacteur nucleotidique ou flavinique — aldo-ceto-reductases a NADPH (`20` et `98 nM`), amine oxydases a FAD (huit coumarines entre `0.9` et `9.8 nM`, plus une cyclopropylamine inactivatrice de la LSD1), DHODH, tankyrases, ACMSD. **Cette molecule-ci a ete explicitement testee sur une telle enzyme et n'y touche pas a 100 uM.** C'est un argument de selectivite, et le contre-criblage ne le distingue pas d'une absence de test.

**Descripteurs favorables.** `QED = 0.878`, le meilleur du lot ; `MW = 310.4` ; `max_tanimoto = 0.2121` ; aucune alerte PAINS.

**La reserve de mecanisme demeure, et elle vaut pour les quatre molecules de cette sous-serie** (`CHEMBL3318511`, `CHEMBL3318513`, `CHEMBL3318537`, celle-ci). Le chassis est un **2-(benzylthio)cyclohex-2-ene-1,3-dione** : un 1,3-dicetone enolisable portant un thioether en position 2. Deux problemes distincts. D'abord, les 1,3-dicetones enolisables sont des **chelateurs bidentes de metaux** et apparaissent frequemment comme touches non specifiques sur les metalloenzymes. Ensuite, le vinyl-thioether conjugue a deux carbonyles est un site **d'echange de thiol** : le benzylthiolate peut etre deplace par le glutathion ou par une cysteine de surface.

Aucune alerte PAINS ni Brenk ne detecte ce motif — je l'ai verifie. **Le risque n'est identifiable que par lecture du mecanisme.**

Je note une dispersion inter-conformations de `0.908 kcal/mol`, qui rend le consensus peu interpretable, et **14 contacts de poche dont un seul polaire** pour une molecule qui porte deux carbonyles et un enol.

**Donnees requises, dans cet ordre : stabilite en presence de glutathion (5 mM, 24 h), controle de chelation (ajout d'EDTA au dosage), puis dosage 15-PGDH.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*