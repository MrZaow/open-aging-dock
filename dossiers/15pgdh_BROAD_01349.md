# Dossier d'audit IA — `darolutamide` sur `15-PGDH` (`HPGD`)

- **Identifiant interne** : `15pgdh_BROAD_01349`
- **Cible** : `15-PGDH` (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
- **Molécule** : `darolutamide` (BroadHub `BROAD_01349` · ChEMBL `CHEMBL4297185`)
- **Statut clinique connu** : Approuvé (`max_phase = 4.0`, *Nubeqa*) — antagoniste du récepteur des androgènes (AR)
- **Verdict d'audit IA** : **`REJECTED_CLINICAL_SAFETY`** *(écarté comme candidat de repositionnement gériatrique)*

---

## 1. Scores & contacts 3D (AutoDock Vina 1.2.7 ensemble)

- **Affinité consensus (ensemble 2 conformations)** : **`-9,870 kcal/mol`** (seuil cible Q25 : `-9,74 kcal/mol`)
  - Conformation 1 (`9PFL` avec `NAD`) : **`-10,120 kcal/mol`**
  - Conformation 2 (`9PFM` avec `NAD`) : **`-9,621 kcal/mol`**
- **Nouveauté structurale** : Tanimoto max vs inhibiteurs `15-PGDH` connus = **`0,1429`** (`< 0,40`)
- **Profil physico-chimique** : `QED = 0,5892`
- **Contacts 3D dans la poche catalytique** : `18` résidus en contact (`5` contacts polaires), incluant `NAD302_A`, `ASN95_A`, `GLN148_A`, `GLY184_A`, `MET143_A`, `MET213_A`.

---

## 2. Revue bibliographique PubMed & ChEMBL

*(Données issues de **PubMed** / NCBI E-utilities et de la base **ChEMBL** — consulter les conditions d'utilisation PubMed et ChEMBL avant toute réutilisation.)*

- **Lien direct `darolutamide` ↔ `15-PGDH` (`HPGD`) sur PubMed** : **0 publication trouvée**.
- **Mécanisme et indications (ChEMBL `CHEMBL4297185`)** :
  - **Antagoniste direct du récepteur des androgènes** (`CHEMBL1871`, action `ANTAGONIST`, `max_phase = 4`).
  - Indiqué exclusivement en oncologie : **carcinome / adénocarcinome de la prostate** (cancer résistant à la castration non métastatique ou hormonosensible métastatique).
- **Littérature PubMed (sénescence / anti-androgènes)** :
  - Les publications associant le darolutamide à la sénescence concernent l'induction ou la modulation de sénescence **dans des cellules de cancer de la prostate résistant à la castration** (mécanisme oncologique via le récepteur des androgènes) — https://pubmed.ncbi.nlm.nih.gov/40368177/ , https://pubmed.ncbi.nlm.nih.gov/32562083/ , https://pubmed.ncbi.nlm.nih.gov/33134178/ , https://pubmed.ncbi.nlm.nih.gov/33559101/ , https://pubmed.ncbi.nlm.nih.gov/42398064/

---

## 3. Justification clinique de l'exclusion (`REJECTED_CLINICAL_SAFETY`)

Même si sa complémentarité stérique 3D avec la poche de `15-PGDH` passe les filtres biophysiques, **le darolutamide est médicalement inadapté comme candidat anti-vieillissement chronique** :

1. **Effet principal anti-androgénique incompatible avec le bien-vieillir** : le blocage systémique du récepteur aux androgènes favorise à moyen/long terme la **sarcopénie** (perte de masse musculaire), la **perte de densité minérale osseuse (ostéopénie/ostéoporose)**, la fatigue et des troubles métaboliques — exactement l'inverse de l'effet recherché en gériatrie préventive.
2. **Utilisation exclusivement oncologique** : son rapport bénéfice/risque n'est justifié que face à un cancer de la prostate évolutif.

**Seul intérêt théorique résiduel** : le squelette chimique *pyrazole-carboxamide* pourrait servir de point de départ en chimie médicinale pour concevoir un analogue modifié ayant **totalement perdu** son affinité pour le récepteur aux androgènes tout en conservant l'interaction potentielle avec `15-PGDH`. Aucun test clinique de repositionnement direct n'est recommandé.
