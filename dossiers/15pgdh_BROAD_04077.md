# Dossier d'audit IA — `SP-141` sur `15-PGDH` (`HPGD`)

- **Identifiant interne** : `15pgdh_BROAD_04077`
- **Cible** : `15-PGDH` (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
- **Molécule** : `SP-141` (BroadHub `BROAD_04077` · ChEMBL `CHEMBL4303369`)
- **Statut clinique connu** : Préclinique (agent anticancéreux inhibiteur de `MDM2`)
- **Verdict d'audit IA** : **`REJECTED_CLINICAL_SAFETY`** *(agent cytotoxique anti-MDM2 à 380 nM — toxicité incompatible avec un usage anti-âge)*

---

## 1. Scores & contacts 3D (AutoDock Vina 1.2.7 ensemble)

- **Affinité consensus (ensemble 2 conformations)** : **`-10,995 kcal/mol`** (seuil cible Q25 : `-9,74 kcal/mol`)
  - Conformation 1 (`9PFL` avec `NAD`) : **`-11,611 kcal/mol`**
  - Conformation 2 (`9PFM` avec `NAD`) : **`-10,380 kcal/mol`**
- **Nouveauté structurale** : Tanimoto max vs inhibiteurs `15-PGDH` connus = **`0,2027`** (`< 0,40`)
- **Profil physico-chimique** : **`QED = 0,4624`** (`MW = 324,38`, `cLogP = 5,54`, 0 alerte PAINS mais lipophilie élevée et structure polyaromatique plane naphtyl-pyrido[b]indole)
- **Contacts 3D dans la poche catalytique** : **`12`** résidus en contact (`1` contact polaire), incluant **`NAD302_A`**, **`SER138_A`**, `GLN148_A`, `GLY184_A`, `LEU139_A`, `MET143_A`, `MET213_A`, `PHE185_A`, `PRO183_A`, `THR246_A`.

---

## 2. Revue bibliographique PubMed & ChEMBL

*(Données issues de **PubMed** / NCBI E-utilities et de **ChEMBL**.)*

- **Lien direct `SP-141` ↔ `15-PGDH` (`HPGD`) sur PubMed** : **0 publication trouvée**.
- **Activité biologique & toxicité cellulaire (ChEMBL `CHEMBL4303369`)** :
  - Cytotoxicité sub-micromolaire sur lignées cancéreuses humaines (MTT 72h) : **`IC50 = 380 nM`** sur cancer du pancréas, **`IC50 = 390 nM`** sur cancer du sein.
  - Répression de l'oncoprotéine **`c-Myc`** dans les cellules pancréatiques `PANC-1` et `ASPC1` (`IC50 < 500 nM`).
- **Publications PubMed** :
  - Inhibiteur pyrido[b]indole de **`MDM2`** dans le cancer du sein (*Nat Commun*, 2014) — https://pubmed.ncbi.nlm.nih.gov/25271708/
  - Thérapie antitumorale cérébrale ciblant `MDM2` (*Cells*, 2020) — https://pubmed.ncbi.nlm.nih.gov/32630235/
  - Pharmacocinétique murine initiale de l'agent anticancéreux `SP-141` (*Biomed Chromatogr*, 2015) — https://pubmed.ncbi.nlm.nih.gov/25294254/
  - Activité antifongique via `Trs85` (*Plant Commun*, 2024) — https://pubmed.ncbi.nlm.nih.gov/37771153/

---

## 3. Justification du verdict (`REJECTED_CLINICAL_SAFETY`)

1. **Inhibiteur cytotoxique de MDM2 / c-Myc (`380 nM`)** : les inhibiteurs de `MDM2` déclenchent l'apoptose p53-dépendante et exposent en clinique à des cytopénies (thrombocytopénie, neutropénie) et toxicités digestives incompatibles avec une thérapie préventive de longévité.
2. **Mauvaises propriétés physico-chimiques** : `cLogP = 5,54`, `QED = 0,4624` et cœur aromatique très plan favorisant les interactions hydrophobes non spécifiques (risque d'intercalation / agrégation).
3. **Conclusion** : excellent score Vina expliqué par l'empilement aromatique dans la poche hydrophobe de `15-PGDH`, mais **strictement écarté** sur le plan clinique et pharmacologique.
- **Référence ChEMBL** : https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4303369
