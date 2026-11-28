# Dossier d'audit IA — `CHEMBL114536` sur `15-PGDH` (`HPGD`)

- **Identifiant interne** : `15pgdh_CHEMBL114536`
- **Cible** : `15-PGDH` (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
- **Molécule** : `CHEMBL114536` (Catalogue ChEMBL 37 — benzotriazole–propargyl–benzylpipéridine)
- **Statut clinique connu** : Préclinique (`Catalog`, aucune donnée clinique humaine)
- **Verdict d'audit IA** : **`PROMISING_NOVEL`** *(meilleur score 3D global reproductible à `-11,49 kcal/mol` — tête de série préclinique à tester in vitro avec contre-crible NMDA NR2B)*

---

## 1. Scores & contacts 3D (AutoDock Vina 1.2.7 ensemble)

- **Affinité consensus (ensemble 2 conformations)** : **`-11,491 kcal/mol`** (seuil cible Q25 : `-9,74 kcal/mol`)
  - Conformation 1 (`9PFL` avec `NAD`) : **`-11,591 kcal/mol`**
  - Conformation 2 (`9PFM` avec `NAD`) : **`-11,391 kcal/mol`**
  - *Re-vérification indépendante Windows (`verify_submissions.py`)* : **`-11,476 kcal/mol`** (`delta = 0,015 kcal/mol`, verdict **`PASS_PEARL`** confirmé).
- **Nouveauté structurale** : Tanimoto max vs inhibiteurs `15-PGDH` connus = **`0,1558`** (`< 0,40`)
- **Profil physico-chimique** : **`QED = 0,7349`** (`MW = 344,46`, `cLogP = 3,65`, 0 alerte PAINS)
- **Contacts 3D dans la poche catalytique** : **`17`** résidus en contact (**`2`** contacts polaires), incluant **`NAD302_A`**, `ALA140_A`, `ASN95_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `LEU191_A`, `MET143_A`.

---

## 2. Revue bibliographique PubMed & ChEMBL

*(Données issues de **PubMed** / NCBI E-utilities et de **ChEMBL**.)*

- **Lien direct `CHEMBL114536` ↔ `15-PGDH` (`HPGD`) sur PubMed** : **0 publication trouvée** (`0` article PubMed indexé sous cet identifiant).
- **Activité biologique connue dans ChEMBL (`CHEMBL114536`)** :
  - Série publiée dans *J. Med. Chem.* comme antagoniste des récepteurs NMDA **`NR1A/2B`** (`CHEMBL2015`) :
    - `NR1A/2B` : **`IC50 = 220 nM`**
    - `NR1A/2A` : `IC50 > 100 000 nM`
    - `NR1A/2C` : `IC50 > 100 000 nM`
  - **`0` alerte `drug_warning`** (molécule préclinique de chimie médicinale, jamais testée chez l'humain).

---

## 3. Justification du verdict (`PROMISING_NOVEL`)

1. **Meilleur candidat 3D de toute la campagne (`-11,491 kcal/mol`)** : score de consensus nettement supérieur au seuil (`-9,74 kcal/mol`) et à `losmapimod` (`-9,922 kcal/mol`), confirmé sur les 2 conformations PDB avec un écart inter-machines de seulement **`0,015 kcal/mol`**, `2` contacts polaires dont le cofacteur **`NAD302_A`**, et une très forte nouveauté structurale (`Tanimoto = 0,1558`).
2. **Différence clé par rapport au repositionnement clinique (`losmapimod`)** : `CHEMBL114536` est une **tête de série préclinique** (pas un médicament prêt pour la clinique). Elle présente en outre une activité connue à **`220 nM` sur NMDA NR2B** et un motif propargylamine à surveiller en métabolisme/sécurité.
3. **Stratégie recommandée** : valider d'abord l'inhibition enzymatique réelle sur `15-PGDH` ; si **`IC50 <= 1 µM`** est confirmé, concevoir des analogues **périphériques non-BHE** ou remplaçant l'alcyne interne afin d'éliminer la composante NMDA NR2B tout en conservant l'ancrage benzotriazole–pipéridine.

---

## 4. Protocole de validation enzymatique 48h ($IC_{50}$)

- **Test recommandé** : dosage fluorométrique/spectrophotométrique sur **15-PGDH humaine recombinante** (`PGE2` + `NAD+`, suivi NADH à `340 nm` ou `Ex 340 nm / Em 460 nm`).
- **Gamme de concentrations** : courbe à **8 points** de **`10 nM` à `100 µM`** en triplicat (`DMSO <= 0,5 %`, avec `0,01 % Triton X-100` pour exclure l'agrégation colloïdale).
- **Contrôles** : positif **`SW033291`**, négatif `DMSO`, blanc optique sans enzyme.
- **Contre-crible obligatoire en étape 2** : panel **`NMDA NR2B`** (objectif : sélectivité `15-PGDH / NR2B > 10x` sur analogues optimisés) + stabilité microsomale hépatique (présence d'un alcyne).
- **Référence ChEMBL** : https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL114536
