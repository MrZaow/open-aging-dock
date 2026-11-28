# Dossier d'audit IA — `roluperidone` sur `15-PGDH` (`HPGD`)

- **Identifiant interne** : `15pgdh_BROAD_03804`
- **Cible** : `15-PGDH` (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
- **Molécule** : `roluperidone` (BroadHub `BROAD_03804` · ChEMBL `CHEMBL4297605`)
- **Statut clinique connu** : Phase 2 / Phase 3 (`max_phase = 3.0` dans ChEMBL) — candidat antipsychotique pour les symptômes négatifs de la schizophrénie
- **Verdict d'audit IA** : **`REJECTED_CLINICAL_SAFETY`** *(neuropharmacologie centrale nanomolaire 5-HT2A / Sigma-2 incompatible avec une prévention gériatrique chronique)*

---

## 1. Scores & contacts 3D (AutoDock Vina 1.2.7 ensemble)

- **Affinité consensus (ensemble 2 conformations)** : **`-10,355 kcal/mol`** (seuil cible Q25 : `-9,74 kcal/mol`)
  - Conformation 1 (`9PFL` avec `NAD`) : **`-10,726 kcal/mol`**
  - Conformation 2 (`9PFM` avec `NAD`) : **`-9,983 kcal/mol`**
- **Nouveauté structurale** : Tanimoto max vs inhibiteurs `15-PGDH` connus = **`0,1757`** (`< 0,40`)
- **Profil physico-chimique** : **`QED = 0,7620`** (`MW = 366,44`, `cLogP = 3,38`, 0 alerte PAINS)
- **Contacts 3D dans la poche catalytique** : **`17`** résidus en contact (`4` contacts polaires), incluant **`NAD302_A`**, `ALA140_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `LEU191_A`, `MET143_A`, `PHE185_A`.

---

## 2. Revue bibliographique PubMed & ChEMBL

*(Données issues de **PubMed** / NCBI E-utilities et de **ChEMBL**.)*

- **Lien direct `roluperidone` ↔ `15-PGDH` (`HPGD`) sur PubMed** : **0 publication trouvée**.
- **Mécanisme et affinités primaires mesurées (ChEMBL `CHEMBL4297605`)** :
  - Antagoniste à haute affinité du récepteur sérotoninergique **`5-HT2A`** (`Ki = 7,5 nM`).
  - Liaison nanomolaire au récepteur **`5-HT1A`** (`Ki = 7,53 nM`) et au récepteur intracellulaire **`Sigma-2`** (`Ki = 8,19 – 8,20 nM`), avec faible affinité pour `Sigma-1` (`Ki >= 1 000 nM`).
  - Indication clinique étudiée : **schizophrénie** (symptômes négatifs / avolition).
- **Publications cliniques récentes sur PubMed** :
  - Monothérapie dans les symptômes négatifs de la schizophrénie (*Int J Neuropsychopharmacol*, 2025) — https://pubmed.ncbi.nlm.nih.gov/40392301/
  - Analyse d'intervention en réseau sur l'avolition (*Eur Neuropsychopharmacol*, 2024) — https://pubmed.ncbi.nlm.nih.gov/39024856/
  - Revue des thérapies innovantes dans la schizophrénie (2025–2026) — https://pubmed.ncbi.nlm.nih.gov/40161932/ , https://pubmed.ncbi.nlm.nih.gov/42162691/

---

## 3. Justification du verdict (`REJECTED_CLINICAL_SAFETY`)

1. **Cibles centrales nanomolaires incompatibles avec le vieillissement sain** : la rolupéridone bloque `5-HT2A`, `5-HT1A` et `Sigma-2` à **`7,5 – 8,2 nM`**, soit des concentrations probablement bien inférieures à une éventuelle inhibition de `15-PGDH`. Une exposition chronique chez des sujets âgés expose à des effets indésirables centraux et cardiovasculaires (sédation, hypotension orthostatique, chutes, risques métaboliques/psychotropes).
2. **Statut réglementaire non abouti** : molécule développée exclusivement en psychiatrie lourde, non autorisée pour un usage préventif général.
3. **Intérêt structural éventuel** : la forte affinité prédite (`-10,355 kcal/mol`, `4` contacts polaires) s'explique par le motif phtalimidine–pipéridine–fluorophényléthanone ; ce squelette ne serait exploitable qu'après modification chimique lourde supprimant la liaison `5-HT2A`/`Sigma-2` (ex. suppression de l'amine basique tertiaire).
- **Référence ChEMBL** : https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4297605
