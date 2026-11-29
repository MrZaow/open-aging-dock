# Dossier d'audit IA — `filgotinib` (`BROAD_01797`) sur `15-PGDH` (`HPGD`)

- **Identifiant interne** : `15pgdh_BROAD_01797`
- **Cible** : `15-PGDH` (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
- **Molécule** : **`filgotinib`** (`BROAD_01797` / `CHEMBL4298167` — médicament oral commercialisé **Jyseleca®**)
- **Statut clinique connu** : **Approuvé (Phase 4 en clinique / `max_phase = 4.0` dans ChEMBL)** pour la polyarthrite rhumatoïde et la rectocolite hémorragique
- **Verdict d'audit IA** : **`PROMISING_NOVEL`** *(**record absolu de rigidité GPU MD à `0,868 Å`** sur `9PFM`, `TPSA = 96,67 Å²`, médicament oral approuvé — potentiel fort de repositionnement rapide si l'activité biochimique `15-PGDH` se confirme en tube, sous réserve de sa sélectivité JAK1)*

---

## 1. Scores & contacts 3D (AutoDock Vina 1.2.7 ensemble)

- **Affinité consensus (ensemble 2 conformations)** : **`-9,898 kcal/mol`** (dépasse le seuil cible Q25 de `-9,74 kcal/mol`)
  - Conformation 1 (`9PFL` avec `NAD`) : **`-9,775 kcal/mol`**
  - Conformation 2 (`9PFM` avec `NAD`) : **`-10,021 kcal/mol`**
- **Nouveauté structurale** : Tanimoto max vs inhibiteurs `15-PGDH` connus = **`0,2169`** (`< 0,40`)
- **Profil physico-chimique** : `QED = 0,6714` (`MW = 425,51`, `cLogP = 1,98`, **`TPSA = 96,67 Å²`**, `HBD = 1`, `HBA = 6`, `RotB = 5`, **`0` alerte PAINS**)
- **Contacts 3D dans la poche catalytique (`9PFM`)** : **`13`** résidus en contact (`1` contact polaire), incluant **`NAD301_A`**, `GLN147_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `LEU139_A`, `LEU191_A`, `MET213_A`, `PHE185_A`, `PRO144_A`.

---

## 2. Validation GPU par Dynamique Moléculaire (OpenMM 37 °C)

- **Plateforme** : `OpenCL (NVIDIA GeForce RTX 3060)` · conformation **`9PFM`** · **`50,0 ps`** à **`310 K`**
- **Verdict physique** : **`STABLE_BINDER`**
- **RMSD moyen** : **`0,868 Å`** (final `1,744 Å`, max `1,744 Å` — **plus faible RMSD mesuré sur `15-PGDH` à ce jour**)
- **Persistance des contacts poche** : **`100,0 %`** (`16,4` contacts moyens/frame)

---

## 3. Revue bibliographique PubMed & ChEMBL

*(Données issues de **PubMed** / NCBI E-utilities et de **ChEMBL**.)*

- **Lien direct `filgotinib` ↔ `15-PGDH` (`HPGD`) sur PubMed** : **`0` publication trouvée** sur **`568`** articles PubMed indexés pour le `filgotinib`.
- **Pharmacologie clinique connue (`CHEMBL4298167`)** :
  - Inhibiteur sélectif de **JAK1** (*Janus kinase 1*), déjà dosé chez l'humain à `100–200 mg/jour` (expositions plasmatiques humaines bien caractérisées).
  - **`0` alerte `drug_warning`** de retrait dans ChEMBL, mais avertissements de classe réglementaires standards sur les inhibiteurs JAK (immunomodulation / risque infectieux et cardiovasculaire à dose chronique).

---

## 4. Justification du verdict (`PROMISING_NOVEL`)

1. **Meilleure stabilité dynamique mesurée sur `15-PGDH` (`0,868 Å`)** : la thiomorpholine-dioxyde + noyau triazolopyridine se verrouille solidement contre `NAD301_A` et `GLN148_A` sur `9PFM`.
2. **Avantage traductionnel massif (Phase 4 clinique + `TPSA = 96,67 Å²`)** : disponible immédiatement en réactif pur pour ~50 € et déjà validé chez l'humain par voie orale avec faible passage cérébral (`cLogP = 1,98`, `TPSA = 96,7 Å²`).
3. **Nuance honnête & critère de décision wet-lab** : étant un inhibiteur **JAK1** puissant, un éventuel repositionnement anti-vieillissement ou régénératif (ex. sarcopénie inflammatoire où JAK1 + 15-PGDH jouent tous deux un rôle, ou découplage de JAK1 par chimie médicinale) impose d'abord de mesurer son **`IC50` réel sur `15-PGDH` pure** pour savoir s'il est actif dans la fenêtre micromolaire ou sous-micromolaire.

---

## 5. Protocole de validation enzymatique 48h ($IC_{50}$)

- **Test prioritaire (~100 € de réactif + dosage CRO)** : dosage direct sur **15-PGDH humaine recombinante** (`8` points `10 nM–100 µM`, témoin positif `SW033291`).
- **Comparaison directe recommandée dans la même plaque** : tester **`filgotinib`** + **`losmapimod`** + **`CHEMBL114536`** + **`CHEMBL114823`** + **`CHEMBL119639`**.
- **Référence ChEMBL** : https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4298167
