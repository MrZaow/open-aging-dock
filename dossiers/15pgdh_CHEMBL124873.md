# Dossier d'audit IA — `CHEMBL124873` sur `15-PGDH` (`HPGD`)

- **Identifiant interne** : `15pgdh_CHEMBL124873`
- **Cible** : `15-PGDH` (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
- **Molécule** : `CHEMBL124873` (Catalogue ChEMBL 37 — *N*-benzylpipéridine–5-hydroxyindole-2-carboxamide)
- **Statut clinique connu** : Préclinique (`Catalog`, aucune donnée clinique humaine)
- **Verdict d'audit IA** : **`UNCERTAIN_NEEDS_DATA`** *(très bon ancrage 3D à `5` contacts polaires + `STABLE_BINDER` `1,287 Å` en MD 37 °C, mais antagonisme NMDA 2B très puissant à `16 nM` nécessitant un contre-crible / analogue non-BHE)*

---

## 1. Scores & contacts 3D (AutoDock Vina 1.2.7 ensemble)

- **Affinité consensus (ensemble 2 conformations)** : **`-11,304 kcal/mol`** (seuil cible Q25 : `-9,74 kcal/mol`)
  - Conformation 1 (`9PFL` avec `NAD`) : **`-11,223 kcal/mol`**
  - Conformation 2 (`9PFM` avec `NAD`) : **`-11,385 kcal/mol`**
- **Nouveauté structurale** : Tanimoto max vs inhibiteurs `15-PGDH` connus = **`0,2368`** (`< 0,40`)
- **Profil physico-chimique** : **`QED = 0,7613`** (`MW = 334,42`, `cLogP = 3,97`, `TPSA = 56,33 Å²`, `HBD = 2`, `HBA = 2`, `RotB = 3`, `0` alerte PAINS)
- **Contacts 3D dans la poche catalytique (`9PFM`)** : **`16`** résidus en contact (**`5`** contacts polaires), incluant **`NAD301_A`**, `ALA140_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `ILE210_A`, `LEU139_A`, `LEU191_A`, `MET143_A`.

---

## 2. Validation GPU par Dynamique Moléculaire (OpenMM 37 °C)

- **Plateforme** : `OpenCL (NVIDIA GeForce RTX 3060)` · conformation **`9PFM`** · **`50,0 ps`** à **`310 K`**
- **Verdict physique** : **`STABLE_BINDER`**
- **RMSD moyen** : **`1,287 Å`** (final `1,623 Å`, max `2,316 Å`)
- **Persistance des contacts poche** : **`100,0 %`** (`15,0` contacts moyens/frame)

---

## 3. Revue bibliographique PubMed & ChEMBL

*(Données issues de **PubMed** / NCBI E-utilities et de **ChEMBL**.)*

- **Lien direct `CHEMBL124873` ↔ `15-PGDH` (`HPGD`) sur PubMed** : **`0` publication trouvée** (`0` article indexé sur PubMed).
- **Activité biologique connue dans ChEMBL (`CHEMBL124873`)** :
  - Antagoniste sous-nanomolaire à faiblement nanomolaire des récepteurs **NMDA NR2B** :
    - `Glutamate receptor ionotropic, NMDA 2B` (`CHEMBL311`, doc `CHEMBL1142862`) : **`IC50 = 16 nM`** et **`18 nM`**
    - `Glutamate NMDA receptor; GRIN1/GRIN2B` (`CHEMBL1907603`, doc `CHEMBL1136340`) : **`IC50 = 39 nM`**
    - `Glutamate [NMDA] receptor` (`CHEMBL2094124`, doc `CHEMBL1136340`) : **`IC50 = 18 nM`**
  - **`0` alerte `drug_warning`** (composé de recherche préclinique).

---

## 4. Justification du verdict (`UNCERTAIN_NEEDS_DATA`)

1. **Points forts structuraux et physiques indéniables** : `5` contacts polaires dans la poche catalytique (meilleur réseau polaire des 3 candidats audités ici) et excellente tenue à 37 °C en MD GPU (`1,287 Å`, `100 %` persistance sur `9PFM`).
2. **Facteur limitant majeur sur le profil de sécurité** : une inhibition **`16–39 nM`** sur le récepteur **NMDA 2B** combinée à un `TPSA = 56,33 Å²` (favorable au passage hémato-encéphalique) expose à des effets centraux NMDA (neurotoxicité / dissociation) incompatibles en l'état avec un usage préventif chronique.
3. **Suite logique** : conserver le motif 5-hydroxyindole-2-carboxamide comme **modèle d'ancrage polaire** sur `15-PGDH`, ou concevoir des analogues chargés/polaires (`TPSA > 90 Å²` ou acide carboxylique périphérique) qui suppriment l'affinité NMDA 2B avant test in vitro.

---

## 5. Protocole de validation enzymatique ($IC_{50}$) & contre-crible

- **Test primaire** : dosage fluorométrique sur **15-PGDH humaine recombinante** (`8` points `10 nM–100 µM`, témoin positif `SW033291`, `0,01 % Triton X-100`).
- **Contre-crible indispensable** : panel **NMDA `GRIN1/GRIN2B`** en parallèle sur tout analogue dérivé (objectif : perte totale d'activité NMDA > `10 µM`).
- **Référence ChEMBL** : https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL124873
