# Audit IA — `CHEMBL115074` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL115074`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `NC(=O)C1CCN(CCOc2ccc(Cc3ccccc3)cc2)CC1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.926 kcal/mol`** (conformations : `-9.843` / `-10.009` kcal/mol)
- Dispersion inter-conformations : `0.166 kcal/mol`
- Nouveaute : Tanimoto max `0.3134` · QED `0.8445`
- Contacts de poche : `17` dont `1` polaire(s)
- Residus contactes : `ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD301_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 338.45` · `AlogP = 2.85` · `QED = 0.84` · `PSA = 55.56` · `HBA/HBD = 3/1` · `RotB = 7` · violations Ro5 : `0`

## 3. Bioactivites annotees — 4 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Leukotriene A-4 hydrolase | Homo sapiens | `IC50` | **`130 nM`** |
| Homo sapiens | Homo sapiens | `IC50` | **`640 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Leukotriene A-4 hydrolase a `130 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL115074` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Troisieme inhibiteur de la LTA4 hydrolase du vivier, et le mieux profile des trois.**

| Cible | Valeur |
|---|---|
| Leucotriene A4 hydrolase (recombinante humaine) | `IC50 = 130 nM` |
| Production de LTB4, sang total humain | `IC50 = 640 nM` |

`130 nM` est au-dessus du seuil de `100 nM` — de 30 % — donc `propre` pour le filtre. Mais la confirmation en sang total etablit une activite effective en milieu physiologique.

**La serie est maintenant claire.** Trois composes du vivier partagent le chassis 4-benzylphenol O-alkyle par une chaine ethylenique portant une piperidine, et leur relation structure-activite est coherente :

| Molecule | Substituant sur la piperidine | LTA4H | Sang total |
|---|---|---|---|
| `CHEMBL112522` | aucun (piperidine simple) | **`55 nM`** | `170 nM` |
| `CHEMBL115074` (celle-ci) | carboxamide primaire | `130 nM` | `640 nM` |
| `CHEMBL114654` | acide carboxylique | `280 nM` | `290 nM` |

L'ajout d'une tete polaire coute progressivement de l'affinite. **Les scores d'amarrage correspondants sont `-10.418`, `-9.926` et `-10.058 kcal/mol` : l'ordre ne reproduit pas celui de la puissance.**

**Bilan de la cascade des eicosanoides dans ce vivier.** L'amarrage contre la poche de la 15-PGDH a selectionne des ligands de six acteurs de cette cascade : la **5-lipoxygenase** (six composes mesures, `24` a `40000 nM`), la **LTA4 hydrolase** (trois composes, `55`, `130` et `280 nM`, tous confirmes en sang total), les **aldo-ceto-reductases** AKR1B1/AKR1B10 (`98` et `20 nM`, l'AKR1B1 metabolisant elle-meme les prostaglandines), le **recepteur CysLT1** (`110 nM`), les **quatre recepteurs de la PGE2** (`CHEMBL124199`, EP2 `150 nM`) et les **cyclooxygenases** COX-1 et COX-2.

**Cette convergence a deux lectures, et il faut donner les deux.** Elle indique que la poche modelisee se comporte reellement comme un site de reconnaissance de mediateur lipidique, ce qui est un bon signe pour le modele. Et elle signifie que **tout essai in vivo d'inflammation ou de regeneration rendrait un resultat positif pour plusieurs de ces composes sans que la 15-PGDH y soit pour rien.** Je recommande d'ajouter 5-LOX, LTA4H, COX-1/COX-2, AKR1B1 et le panel des recepteurs prostanoides au contre-criblage obligatoire du programme.

**Elements favorables, et ils sont parmi les meilleurs du vivier.** `QED = 0.845` ; `cLogP = 2.85`, parmi les plus bas des 186 molecules auditees ; `max_tanimoto = 0.3134` ; dispersion inter-conformations de `0.166 kcal/mol` ; 17 contacts de poche. Le carboxamide primaire est un groupe polaire neutre, bien tolere en pharmacocinetique.

**Verdict `UNCERTAIN` et non `REJECTED`.** La valeur est au-dessus du seuil, le risque est un confondant experimental plutot qu'une toxicite, et le profil physicochimique est l'un des plus propres du vivier. **Donnees requises : dosage 15-PGDH direct, et contre-crible LTA4H systematique sur tous les benzylphenols du vivier avant tout passage in vivo.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*