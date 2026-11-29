# Audit IA — `BROAD_01573` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_BROAD_01573`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1cc(Oc2ccc3nc(COc4ccc(C[C@H]5SC(=O)NC5=O)cc4)n(C)c3c2)cc(C)c1N`
- **Source** : BroadHub · windows-arm64 · phase `Phase 2`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.46 kcal/mol`** (conformations : `-10.675` / `-10.245` kcal/mol)
- Dispersion inter-conformations : `0.430 kcal/mol`
- Nouveaute : Tanimoto max `0.2532` · QED `0.341`
- Contacts de poche : `17` dont `4` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.258 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `EFATUTAZONE` · type `None` · max_phase `2.0`
- `MW = 502.60` · `AlogP = 5.04` · `QED = 0.34` · `PSA = 108.47` · `HBA/HBD = None/None` · `RotB = 7` · violations Ro5 : `None`

## 3. Bioactivites annotees — 4 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Peroxisome proliferator-activated receptor gamma | Homo sapiens | `EC50` | **`0.038 nM`** |

> Hors-cible le plus puissant : **Peroxisome proliferator-activated receptor gamma a `0.038 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `efatutazone` : **29** publication(s) — PMID 35751129, 34135000, 33292371, 32055496, 30400020, 30241907
  - PMID `35751129` (2023, *J Biomol Struct Dyn*) — In-silico discovery of inhibitors against human papillomavirus E1 protein.
  - PMID `34135000` (2021, *Cancer Res*) — An AIB1 Isoform Alters Enhancer Access and Enables Progression of Early-Stage Triple-Negative Breast Cancer.
  - PMID `33292371` (2020, *Thyroid Res*) — Recent advances in the management of anaplastic thyroid cancer.
  - PMID `32055496` (2020, *Gland Surg*) — Novel treatments for anaplastic thyroid carcinoma.
- Requete croisee (cible / securite) : **9** publication(s)

## 5. Analyse et justification du verdict

### Identification

**Efatutazone**, agoniste `PPAR-gamma` de phase 2, evalue dans le carcinome anaplasique de la thyroide.

La correspondance a ete etablie **par structure**, pas par le nom : une recherche de similarite sur l'API ChEMBL a partir du SMILES du candidat renvoie `CHEMBL3545280` a **100 %** de similarite.

### Un agoniste nucleaire a `38 picomolaires`

L'entree ChEMBL retrouvee par correspondance structurale a **100 %** porte le nom `EFATUTAZONE`, `max_phase = 2`, et une seule activite quantifiee — mais elle est decisive :

| Cible | Mesure | Valeur |
|---|---|---|
| Peroxisome proliferator-activated receptor gamma (*H. sapiens*) | `EC50` | **`0.038 nM`** |

**`38 pM`.** C'est, de loin, l'activite la plus puissante rencontree dans cette file d'audit. A cette puissance, aucune dose produisant une exposition tissulaire utile pour `15-PGDH` ne pourrait eviter une activation massive et complete de `PPAR-gamma`.

### Pourquoi c'est incompatible avec l'objectif du projet

`PPAR-gamma` est le recepteur nucleaire maitre de **l'adipogenese**. Son agonisme pharmacologique — c'est la classe des glitazones — entraine de maniere bien etablie une prise de poids, une retention hydrosodee et un risque d'insuffisance cardiaque, ainsi qu'une **perte osseuse**.

Or l'indication visee par l'inhibition de `15-PGDH` est la restauration de la **masse et de la force musculaires** chez le sujet age. Un agoniste `PPAR-gamma` puissant pousse la differenciation des progeniteurs mesenchymateux vers la voie adipocytaire — c'est-a-dire **exactement l'inverse** de l'effet recherche sur le muscle age, ou l'infiltration graisseuse intramusculaire est un marqueur de deterioration.

Comme pour le pexidartinib, le probleme n'est pas un effet indesirable peripherique : **la pharmacologie primaire du compose s'oppose au but therapeutique**.

### Autres elements releves

- `cLogP` ChEMBL de `5.04` et `QED` de `0.341` — le plus faible de la file. Le profil physico-chimique est mauvais independamment de la pharmacologie.
- La recherche PubMed renvoie **29 publications**, centrees sur le cancer anaplasique de la thyroide (**PMID `33292371`**, 2020, *Thyroid Res* ; **PMID `32055496`**, 2020, *Gland Surg*), ce qui confirme l'identite et le stade de developpement.
- La molecule contient un motif **thiazolidinedione**, groupe associe dans cette classe a des signaux d'hepatotoxicite.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Score d'amarrage `-10.46 kcal/mol`, `17` contacts dont `4` polaire(s), MD `STABLE_BINDER` (RMSD `1.258 A`) — la pose n'est pas en cause, l'identite pharmacologique du compose l'est.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*