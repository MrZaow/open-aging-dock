# Dossier d'audit IA — `CHEMBL120066` sur `15-PGDH` (`HPGD`)

- **Identifiant interne** : `15pgdh_CHEMBL120066`
- **Cible** : `15-PGDH` (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
- **Molécule** : `CHEMBL120066` (Catalogue ChEMBL 37 — *(4-((2,4-difluorophényl)amino)phényl)(2-chlorophényl)méthanone*)
- **Statut clinique connu** : Préclinique (`Catalog`, aucune donnée clinique humaine)
- **Verdict d'audit IA** : **`UNCERTAIN_NEEDS_DATA`** *(bon score Vina `-11,159 kcal/mol` mais dérive significative en dynamique moléculaire GPU 37 °C — **`MARGINAL_BINDER` à `3,158 Å`** — et forte lipophilie **`cLogP = 5,59`**)*

---

## 1. Scores & contacts 3D (AutoDock Vina 1.2.7 ensemble)

- **Affinité consensus (ensemble 2 conformations)** : **`-11,159 kcal/mol`** (seuil cible Q25 : `-9,74 kcal/mol`)
  - Conformation 1 (`9PFL` avec `NAD`) : **`-11,237 kcal/mol`**
  - Conformation 2 (`9PFM` avec `NAD`) : **`-11,081 kcal/mol`**
- **Nouveauté structurale** : Tanimoto max vs inhibiteurs `15-PGDH` connus = **`0,1690`** (`< 0,40`)
- **Profil physico-chimique** : `QED = 0,6253` (`MW = 343,76`, **`cLogP = 5,59`**, `TPSA = 29,10 Å²`, `HBD = 1`, `HBA = 2`, `RotB = 4`, `0` alerte PAINS)
- **Contacts 3D dans la poche catalytique (`9PFL`)** : **`14`** résidus en contact (`2` contacts polaires), incluant **`NAD302_A`**, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE210_A`, `LEU139_A`, `LEU191_A`, `MET143_A`, `PHE185_A`, `PRO183_A`.

---

## 2. Validation GPU par Dynamique Moléculaire (OpenMM 37 °C)

- **Plateforme** : `OpenCL (NVIDIA GeForce RTX 3060)` · conformation **`9PFL`** · **`50,0 ps`** à **`310 K`**
- **Verdict physique** : **`MARGINAL_BINDER`**
- **RMSD moyen** : **`3,158 Å`** (final **`3,115 Å`**, max **`3,924 Å`**)
- **Persistance des contacts poche** : `100,0 %` (`16,4` contacts moyens/frame — reste dans l'enveloppe de la poche mais dérive sensiblement de sa pose initiale)

---

## 3. Revue bibliographique PubMed & ChEMBL

*(Données issues de **PubMed** / NCBI E-utilities et de **ChEMBL**.)*

- **Lien direct `CHEMBL120066` ↔ `15-PGDH` (`HPGD`) sur PubMed** : **`0` publication trouvée** (`0` article indexé).
- **Activité biologique connue dans ChEMBL (`CHEMBL120066`)** :
  - `Mitogen-activated protein kinase 14` (p38α MAPK, `CHEMBL2336`, doc `CHEMBL1147484`) : inhibition faible à **`IC50 = 11 000 nM` (`11 µM`)**.
  - `Mus musculus` (`CHEMBL375`, même document) : inhibition à `6 %`.
  - **`0` alerte `drug_warning`**.

---

## 4. Justification du verdict (`UNCERTAIN_NEEDS_DATA`)

1. **Valeur ajoutée directe du filtre GPU MD** : malgré un très bon score de docking statique (`-11,159 kcal/mol`), la simulation physique à 37 °C montre une **dérive de `3,158 Å` (`MARGINAL_BINDER`)**, très en retrait par rapport à `CHEMBL114823` (`0,920 Å`) ou `losmapimod` (`1,407 Å`).
2. **Lipophilie excessive (`cLogP = 5,59`) et solubilité à risque** : ce noyau diphénylamine-benzophénone fluorée/chlorée présente un `cLogP > 5` avec une seule fonction NH faiblement polaire (`TPSA = 29,1 Å²`), facteur classique de liaison hydrophobe non spécifique et de mauvaise solubilité aqueuse.
3. **Décision de priorisation** : **ne pas financer en test wet-lab en priorité** ; privilégier plutôt les candidats `STABLE_BINDER` (< `1,5 Å`) comme `losmapimod`, `CHEMBL114536` et `CHEMBL114823`. Ne reconsidérer qu'après optimisation polaire réduisant le `cLogP < 4` si le motif montre un ancrage stable sur des simulations ≥ `200 ps`.

---

## 5. Protocole de contrôle minimal (si testé ultérieurement)

- **Vérification solubilité / agrégation obligatoire** : dosage DLS / néphélométrie et essai **15-PGDH recombinante** impérativement supplémenté en **`0,01–0,05 % Triton X-100`** (afin d'écarter tout artefact d'agrégation colloïdale lié au `cLogP = 5,59`).
- **Référence ChEMBL** : https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL120066
