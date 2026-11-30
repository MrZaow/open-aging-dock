# Audit IA — `CHEMBL96138` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL96138`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `CC(=O)Nc1ccc2c(c1)/C(=N\Cc1ccc(C)cc1)N=C2NCc1ccc(C)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.027 kcal/mol`** (conformations : `-9.664` / `-10.391` kcal/mol)
- Dispersion inter-conformations : `0.727 kcal/mol`
- Nouveaute : Tanimoto max `0.2027` · QED `0.6369`
- Contacts de poche : `13` dont `1` polaire(s)
- Residus contactes : `GLN147_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, MET143_A, MET213_A, NAD301_A, PHE185_A, PRO144_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 410.52` · `AlogP = 4.76` · `QED = 0.64` · `PSA = 65.85` · `HBA/HBD = 3/2` · `RotB = 5` · violations Ro5 : `0`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| C3a anaphylatoxin chemotactic receptor | Homo sapiens | `IC50` | **`32000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est C3a anaphylatoxin chemotactic receptor a `32000 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL96138` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Une seule mesure, negative, et une structure qui pose plus de questions qu'elle n'en resout.**

Unique entree : `IC50 = 32000 nM` sur le recepteur C3a de l'anaphylatoxine (liaison du C3a sur neutrophiles humains). Micromolaire : `propre` pour le filtre, et sur cette cible c'est exact.

**Mais la molecule est une bis-imine, et c'est un probleme de stabilite avant d'etre un probleme de pharmacologie.** Le chassis est un isoindole portant une **imine exocyclique** (`C(=N\Cc1ccc(C)cc1)`) et une amidine. Une imine N-alkylee non stabilisee s'hydrolyse en milieu aqueux pour redonner l'amine et l'aldehyde correspondants. Trois consequences :

1. **L'espece reellement presente dans le dosage n'est peut-etre pas celle dessinee.** Le SMILES amarre, et donc le score de `-10.027 kcal/mol`, peut correspondre a une molecule qui n'existe pas en solution aqueuse au-dela de quelques heures.
2. **L'hydrolyse libererait un aldehyde aromatique** (le 4-methylbenzaldehyde), qui est lui-meme un electrophile reactif vis-a-vis des amines et des thiols.
3. **Aucune donnee de stabilite n'existe** — ni en tampon, ni en plasma.

Je signale ce point parce qu'il concerne une categorie que ni le contre-criblage par affinite, ni les catalogues PAINS et Brenk, ni les descripteurs physicochimiques ne couvrent : **la question de savoir si le compose teste est bien le compose decrit.** Pour un vivier constitue par amarrage a partir de SMILES de catalogue, c'est une verification qui devrait preceder toute depense d'essai.

Autres reserves : `cLogP = 4.76`, `QED = 0.637`, **13 contacts de poche dont un seul polaire** pour une molecule qui porte un acetamide, une amidine et une imine — soit trois fonctions polaires qu'aucune n'est engagee dans la pose proposee. Dispersion inter-conformations de `0.727 kcal/mol`.

**Donnees requises : stabilite en tampon aqueux pH 7.4 et en plasma (LC-MS a 0, 1, 6 et 24 h) avant toute autre depense.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*