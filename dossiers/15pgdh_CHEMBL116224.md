# Dossier d'audit IA — `CHEMBL116224` sur `15-PGDH` (`HPGD`)

- **Identifiant interne** : `15pgdh_CHEMBL116224`
- **Cible** : `15-PGDH` (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
- **Molécule** : `CHEMBL116224` (Catalogue ChEMBL 37 — oxindole–propargyl–benzylpipéridine)
- **Statut clinique connu** : Préclinique (`Catalog`, aucune donnée clinique humaine)
- **Verdict d'audit IA** : **`UNCERTAIN_NEEDS_DATA`** *(score et QED remarquables, mais activité hors-cible NMDA NR2B à 110 nM, 1 seul contact polaire et verdict local Stage 2 limite)*

---

## 1. Scores & contacts 3D (AutoDock Vina 1.2.7 ensemble)

- **Affinité consensus (soumission MacBook M1)** : **`-11,377 kcal/mol`** (seuil cible Q25 : `-9,74 kcal/mol`)
  - Conformation 1 (`9PFL` avec `NAD`) : **`-11,324 kcal/mol`**
  - Conformation 2 (`9PFM` avec `NAD`) : **`-11,431 kcal/mol`**
  - *Re-vérification indépendante Windows (`verify_submissions.py`)* : **`-11,268 kcal/mol`** (`delta = 0,109 kcal/mol`, classé `PASS_STRONG_HIT` sur le seuil strict de contacts polaires).
- **Nouveauté structurale** : Tanimoto max vs inhibiteurs `15-PGDH` connus = **`0,2027`** (`< 0,40`)
- **Profil physico-chimique** : **`QED = 0,8647`** (`MW = 344,46`, `cLogP = 3,49`, 0 alerte PAINS)
- **Contacts 3D dans la poche catalytique** : **`18`** résidus en contact (**`1`** seul contact polaire), incluant `ALA140_A`, `ALA146_A`, `ASN95_A`, `GLN147_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `ILE210_A`, `LEU139_A`.

---

## 2. Revue bibliographique PubMed & ChEMBL

*(Données issues de **PubMed** / NCBI E-utilities et de **ChEMBL**.)*

- **Lien direct `CHEMBL116224` ↔ `15-PGDH` (`HPGD`) sur PubMed** : **0 publication trouvée** (`0` article PubMed indexé sous cet identifiant).
- **Activité biologique connue dans ChEMBL (`CHEMBL116224`)** :
  - Série issue de *J. Med. Chem.* évaluée comme antagoniste sélectif des récepteurs glutamatergiques NMDA **`NR1A/2B`** (`CHEMBL2015`) :
    - `NR1A/2B` : **`IC50 = 110 nM`**
    - `NR1A/2A` : `IC50 > 100 000 nM`
    - `NR1A/2C` : `IC50 > 100 000 nM`
- **Sécurité / ADME** : aucune donnée clinique humaine, toxicologique, hERG ou pharmacocinétique disponible dans ChEMBL.

---

## 3. Justification du verdict (`UNCERTAIN_NEEDS_DATA`)

1. **Excellent profil *drug-like* (`QED = 0,8647`) mais ancrage polaire minimal (`1` contact polaire)** : la re-vérification croisée confirme une forte affinité Vina (`-11,268` à `-11,377 kcal/mol`), mais avec un seul contact polaire dans la poche et une variabilité marginale aux bornes Stage 2 (`PASS_STRONG_HIT`).
2. **Hors-cible CNS potentiellement limitante (`NMDA NR2B` à `110 nM`)** : un antagoniste NMDA NR2B puissant passant la barrière hémato-encéphalique peut provoquer sédation, troubles cognitifs ou effets dissociatifs chez le sujet âgé.
3. **Prochaine étape recommandée (chimie médicinale)** : si la série oxindole-pipéridine est explorée sur `15-PGDH`, privilégier d'abord son analogue **`CHEMBL114536`** (meilleur score `-11,491`, `2` contacts polaires dont `NAD302_A`, `PASS_PEARL` reproductible) puis concevoir des analogues **périphériques** (polaires / non-perméants BHE) ou sans pharmacophore NMDA NR2B.
- **Référence ChEMBL** : https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL116224
