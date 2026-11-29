# Dossier d'audit IA — `CHEMBL114790` sur `15-PGDH` (`HPGD`)

- **Identifiant interne** : `15pgdh_CHEMBL114790`
- **Cible** : `15-PGDH` (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
- **Molécule** : `CHEMBL114790` (Catalogue ChEMBL 37 — biphényl-acétamide de 3-cyclopropyl-pyrazol-5-amine)
- **SMILES** : `Cc1cccc(-c2ccc(CC(=O)Nc3cc(C4CC4)[nH]n3)cc2)c1`
- **Statut clinique connu** : Préclinique (`Catalog`, aucune donnée clinique humaine)
- **Verdict d'audit IA** : **`REJECTED_CLINICAL_SAFETY`** *(inhibiteur CDK2/cycline A à `9 nM`, cytotoxicité cellulaire démontrée — antimitotique incompatible avec un usage préventif chronique)*

---

## 1. Scores & contacts 3D (AutoDock Vina 1.2.7 ensemble)

- **Affinité consensus** : **`-10,999 kcal/mol`** (seuil cible : `-9,74 kcal/mol`)
  - Conformation 1 (`9PFL`) : **`-11,185 kcal/mol`**
  - Conformation 2 (`9PFM`) : **`-10,813 kcal/mol`**
- **Nouveauté structurale** : Tanimoto max = **`0,2632`**
- **Profil physico-chimique** : **`QED = 0,7258`** (`MW = 331,42`, `cLogP = 4,44`, 0 alerte PAINS)
- **Contacts 3D** : **`14`** résidus, dont **`3`** contacts polaires — `ALA140_A`, `ASN95_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `LEU139_A`, `MET143_A`, `NAD302_A`, `PHE185_A`, `SER138_A`.
- **Soumis par** : nœud `MacBook-Air-de-Robin`

---

## 2. Revue bibliographique PubMed & ChEMBL

- **Lien `CHEMBL114790` ↔ `15-PGDH` (`HPGD`) sur PubMed** : **0 publication**.
- **Activité biologique connue dans ChEMBL** — `2` mesures sur `2` cibles :

  | Cible | Système | Affinité |
  |---|---|---|
  | **CDK2 / cycline A** | *Homo sapiens*, enzymatique | **`IC50 = 9 nM`** |
  | **A2780** (carcinome ovarien) | *Homo sapiens*, cellulaire | **`IC50 = 205 nM`** |

- **Lecture** : l'aminopyrazole-acétamide est une charnière ATP-compétitive classique des inhibiteurs de kinases cycline-dépendantes. La cytotoxicité cellulaire à `205 nM` sur A2780 confirme que l'inhibition enzymatique se traduit par un effet antiprolifératif en cellule entière.

---

## 3. Justification du verdict (`REJECTED_CLINICAL_SAFETY`)

1. **Cytotoxicité antiproliférative démontrée.** Un inhibiteur CDK2 à `9 nM` bloque la transition G1/S. Les tissus à renouvellement rapide — moelle hématopoïétique, épithélium intestinal, follicules — en subissent les conséquences. C'est l'inverse exact de l'objectif : une stratégie `15-PGDH` vise à **stimuler** la régénération tissulaire, notamment la reconstitution hématopoïétique et la prolifération des cryptes coliques.

2. **Antagonisme pharmacologique direct avec le mécanisme recherché.** L'inhibition de `15-PGDH` agit en élevant la PGE2, qui favorise la prolifération des cellules souches. Un inhibiteur de CDK2 co-administré par la même molécule annulerait cet effet au niveau cellulaire. Même si la double activité était réelle, les deux bras se neutraliseraient.

3. **Précédent interne cohérent.** Le dossier `15pgdh_BROAD_04077` (inhibiteur MDM2/c-Myc cytotoxique) a été rejeté sur le même raisonnement. L'audit applique ici la même règle.

4. **Risque oncologique spécifique à la cible.** Point aggravant propre à `15-PGDH` : l'enzyme est un **suppresseur de tumeur colique documenté**. Sa perte élève la PGE2 locale et favorise la tumorigenèse — les modèles murins *knockout* montrent une forte augmentation du nombre de tumeurs coliques en fond Min. Associer un inhibiteur de `15-PGDH` à un châssis déjà sélectionné pour sa cytotoxicité sur lignée tumorale cumule deux signaux oncologiques opposés et rend l'évaluation de sécurité ininterprétable.

**Recommandation** : écarter. Ajouter un filtre « activité kinase annotée < 100 nM » au contre-criblage des soumissions.

- **Référence ChEMBL** : https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL114790
