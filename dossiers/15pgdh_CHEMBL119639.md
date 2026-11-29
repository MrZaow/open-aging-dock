# Dossier d'audit IA — `CHEMBL119639` sur `15-PGDH` (`HPGD`)

- **Identifiant interne** : `15pgdh_CHEMBL119639`
- **Cible** : `15-PGDH` (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
- **Molécule** : `CHEMBL119639` (Catalogue ChEMBL 37 — *N-(2,2-diphényléthyl)octahydro-2H-benzimidazol-2-imine* chirale)
- **Statut clinique connu** : Préclinique (`Catalog`, aucune donnée clinique humaine)
- **Verdict d'audit IA** : **`PROMISING_NOVEL`** *(top QED `0,8652`, 3e meilleur score global `-11,290 kcal/mol`, **`STABLE_BINDER` `1,750 Å`** en MD 37 °C et zéro signal NMDA/cytotoxique majeur dans ChEMBL)*

---

## 1. Scores & contacts 3D (AutoDock Vina 1.2.7 ensemble)

- **Affinité consensus (ensemble 2 conformations)** : **`-11,290 kcal/mol`** (seuil cible Q25 : `-9,74 kcal/mol`)
  - Conformation 1 (`9PFL` avec `NAD`) : **`-10,653 kcal/mol`**
  - Conformation 2 (`9PFM` avec `NAD`) : **`-11,926 kcal/mol`**
- **Nouveauté structurale** : Tanimoto max vs inhibiteurs `15-PGDH` connus = **`0,1644`** (`< 0,40`)
- **Profil physico-chimique** : **`QED = 0,8652`** (`MW = 333,48`, `cLogP = 4,07`, `TPSA = 36,42 Å²`, `HBD = 2`, `HBA = 3`, `RotB = 5`, **`0` alerte PAINS**)
- **Contacts 3D dans la poche catalytique (`9PFM`)** : **`17`** résidus en contact (**`2`** contacts polaires), incluant `ALA140_A`, `ASN95_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `ILE210_A`, `LEU139_A`, `LEU191_A`, `MET143_A`.

---

## 2. Validation GPU par Dynamique Moléculaire (OpenMM 37 °C)

- **Plateforme** : `OpenCL (NVIDIA GeForce RTX 3060)` · conformation **`9PFM`** · **`50,0 ps`** à **`310 K`**
- **Verdict physique** : **`STABLE_BINDER`**
- **RMSD moyen** : **`1,750 Å`** (final `2,115 Å`, max `2,135 Å`)
- **Persistance des contacts poche** : **`100,0 %`** (`17,0` contacts moyens/frame)

---

## 3. Revue bibliographique PubMed & ChEMBL

*(Données issues de **PubMed** / NCBI E-utilities et de **ChEMBL**.)*

- **Lien direct `CHEMBL119639` ↔ `15-PGDH` (`HPGD`) sur PubMed** : **`0` publication trouvée** (`0` article indexé sur PubMed).
- **Activité biologique connue dans ChEMBL (`CHEMBL119639`)** :
  - `Voltage-dependent L-type calcium channel subunit alpha-1C` (`CHEMBL3762`) : **`IC50 > 1 000 nM`** (inactif / très faible à `1 µM`).
  - Essai de liaison générique (`CHEMBL612545`) : `Kd = 131,83 nM`.
  - **`0` alerte `drug_warning`** (composé préclinique, différent de la famille benzotriazole–NMDA).

---

## 4. Justification du verdict (`PROMISING_NOVEL`)

1. **Nouvelle classe chimique (hors série NMDA)** : contrairement à `CHEMBL114536`, `CHEMBL114823` et `CHEMBL124873` qui appartiennent tous aux antagonistes NMDA NR2B, `CHEMBL119639` repose sur une benzimidazole-imine bicyclique rigide avec un excellent **`QED = 0,8652`** et une très forte nouveauté (`Tanimoto = 0,1644`).
2. **Stabilité physique confirmée à 37 °C** : score Vina record sur `9PFM` (`-11,926 kcal/mol`) confirmé en dynamique moléculaire OpenMM (**`STABLE_BINDER` `1,750 Å`**, `17,0` contacts/frame).
3. **Points de vigilance** : sa basicité potentielle (guanidine/imine cyclique) et son faible `TPSA` (`36,42 Å²`) justifient un contre-crible canal calcique / **hERG** dès l'étape cellulaire.

---

## 5. Protocole de validation enzymatique 48h ($IC_{50}$)

- **Test recommandé** : dosage fluorométrique sur **15-PGDH humaine recombinante** (`PGE2` + `NAD+`, courbe `8` points `10 nM–100 µM` en triplicat avec `0,01 % Triton X-100`, témoin positif **`SW033291`**).
- **Contre-crible** : canal calcique L-type / hERG et solubilité aqueuse à pH 7,4.
- **Référence ChEMBL** : https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL119639
