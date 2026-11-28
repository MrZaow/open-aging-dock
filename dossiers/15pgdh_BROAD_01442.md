# Dossier d'audit IA — `difenpiramide` sur `15-PGDH` (`HPGD`)

- **Identifiant interne** : `15pgdh_BROAD_01442`
- **Cible** : `15-PGDH` (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
- **Molécule** : `difenpiramide` (BroadHub `BROAD_01442` · ChEMBL `CHEMBL1489662`)
- **Statut clinique connu** : Commercialisé (`Launched` dans BroadHub ; indiqué historiquement dans les arthropathies rhumatismales)
- **Verdict d'audit IA** : **`REJECTED_CLINICAL_SAFETY`** *(usage chronique préventif incompatible — profil AINS systémique + signaux qHTS)*

---

## 1. Scores & contacts 3D (AutoDock Vina 1.2.7 ensemble)

- **Affinité consensus (ensemble 2 conformations)** : **`-10,380 kcal/mol`** (seuil cible Q25 : `-9,74 kcal/mol`)
  - Conformation 1 (`9PFL` avec `NAD`) : **`-10,490 kcal/mol`**
  - Conformation 2 (`9PFM` avec `NAD`) : **`-10,269 kcal/mol`**
- **Nouveauté structurale** : Tanimoto max vs inhibiteurs `15-PGDH` connus = **`0,2833`** (`< 0,40`)
- **Profil physico-chimique** : **`QED = 0,7900`** (`MW = 288,35`, `cLogP = 3,93`, 0 alerte PAINS)
- **Contacts 3D dans la poche catalytique** : **`13`** résidus en contact (`2` contacts polaires), incluant **`NAD302_A`**, **`SER138_A`**, `ALA140_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `LEU139_A`, `LEU191_A`, `PHE185_A`, `THR246_A`.

---

## 2. Revue bibliographique PubMed & ChEMBL

*(Données issues de **PubMed** / NCBI E-utilities et de **ChEMBL**.)*

- **Lien direct `difenpiramide` ↔ `15-PGDH` (`HPGD`) sur PubMed** : **0 publication trouvée**.
- **Classe pharmacologique & indications (ChEMBL `CHEMBL1489662`)** :
  - **Anti-inflammatoire non stéroïdien (AINS)** de la famille de l'acide biphénylylacétique (amide N-pyridin-2-ylique, proche du felbinac), indiqué dans les **affections rhumatismales** (*Rheumatic Diseases*).
  - Publications cliniques historiques dans l'arthrose et les arthropathies inflammatoires :
    - Étude clinique dans les arthropathies dégénératives et inflammatoires (*Clin Ter*, 1982) — https://pubmed.ncbi.nlm.nih.gov/7094545/
    - Microcirculation et arthroses traitées par difenpiramide (*Minerva Med*, 1981) — https://pubmed.ncbi.nlm.nih.gov/7312201/
- **Signaux de cribles qHTS dans ChEMBL** :
  - Contre-crible de cytotoxicité sur hépatocytes `HepG2` : **`12,59 µM`** (`Potency = 12 589 nM`).
  - Cribles qHTS de génotoxicité / inhibition de réparation de l'ADN (`ATAD5` / `ELG1` sur `HEK293T`) : **`20,59 – 29,08 µM`**.

---

## 3. Justification du verdict (`REJECTED_CLINICAL_SAFETY`)

1. **Risque de classe AINS chez le sujet âgé** : malgré un score de docking solide (`-10,380 kcal/mol`) et un bon QED (`0,79`), le difenpiramide est un AINS systémique historique. L'exposition chronique préventive aux AINS chez les personnes âgées entraîne un risque élevé de toxicité gastro-intestinale (ulcères/hémorragies), d'insuffisance rénale aiguë/chronique et d'événements cardiovasculaires.
2. **Signaux qHTS et littérature moderne quasi absente** : activité cytotoxique/génotoxique modérée en cribles à haute concentration (`12–29 µM`) et absence de données pharmacovigilance modernes selon les standards actuels.
3. **Piste éventuelle en chimie médicinale** : le squelette biphénylacétamide neutre (sans libération d'acide carboxylique inhibiteur de COX) pourrait théoriquement servir de point de départ synthétique *si* des analogues dépourvus d'activité COX-1/COX-2 étaient conçus — mais la molécule mère est **écartée** du repositionnement clinique.
- **Référence ChEMBL** : https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1489662
