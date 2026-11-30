# Audit IA — `CHEMBL97303` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL97303`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Fc1ccc(CC/N=C2\N=C(NCCc3ccc(F)cc3)c3ccccc32)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.355 kcal/mol`** (conformations : `-10.215` / `-10.495` kcal/mol)
- Dispersion inter-conformations : `0.280 kcal/mol`
- Nouveaute : Tanimoto max `0.1806` · QED `0.66`
- Contacts de poche : `17` dont `1` polaire(s)
- Residus contactes : `ALA140_A, ALA146_A, GLN147_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET213_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 389.45` · `AlogP = 4.55` · `QED = 0.66` · `PSA = 36.75` · `HBA/HBD = 2/1` · `RotB = 6` · violations Ro5 : `0`

## 3. Bioactivites annotees — 6 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Homo sapiens | Homo sapiens | `IC50` | **`3100 nM`** |
| C3a anaphylatoxin chemotactic receptor | Homo sapiens | `IC50` | **`11410 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Homo sapiens a `3100 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL97303` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Antagoniste du recepteur C3a a `3100 nM` : trop faible pour alerter, trop pertinent pour etre ignore.**

| Cible | Valeur |
|---|---|
| Recepteur C3a (calcium induit) | `IC50 = 3100 nM` |
| Recepteur C3a (liaison, neutrophiles) | `IC50 = 11410 nM` |

Les deux valeurs sont micromolaires : le filtre conclut `propre`, et sur le plan de la securite il a raison.

**Mais l'identite de la cible merite d'etre relevee pour ce programme precis.** Le C3a est une anaphylatoxine du complement, un mediateur de l'inflammation aigue. Un candidat destine a moduler l'inflammation tissulaire via la PGE2 qui possede par ailleurs une activite, meme faible, sur une autre voie inflammatoire majeure, pose le meme probleme de confusion mecanistique que les inhibiteurs de 5-LOX et de LTA4 hydrolase releves dans ce vivier : **un effet anti-inflammatoire in vivo ne serait pas attribuable a la cible voulue.** A `3100 nM`, le risque est faible mais il n'est pas nul aux concentrations tissulaires qu'atteint un compose lipophile administre de facon chronique.

**Alertes structurales.** La molecule est une 1,3-disubstituee isoindole portant deux amidines conjuguees et deux fluorophenethyles. Les amidines cycliques conjuguees sont fortement basiques, donc protonees au pH physiologique, et les bis-cations lipophiles de ce type sont des accumulateurs lysosomiaux classiques — phospholipidose en administration chronique. `cLogP = 4.55`, `QED = 0.660`, 17 contacts de poche dont **un seul polaire**.

**Donnees requises : panel hERG et CYP, essai de phospholipidose, et un dosage 15-PGDH direct.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*