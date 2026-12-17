# Dossier d'audit IA — `losmapimod` sur `15-PGDH` (`HPGD`)

- **Identifiant interne** : `15pgdh_BROAD_02565`
- **Cible** : `15-PGDH` (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
- **Molécule** : `losmapimod` (BroadHub `BROAD_02565` · ChEMBL `CHEMBL1088752`)
- **Statut clinique connu** : Phase 3 (`max_phase = 3.0`) — inhibiteur sélectif oral des MAP kinases p38α / p38β
- **Verdict d'audit IA** : **`PROMISING_NOVEL`** *(hypothèse in silico — validation enzymatique $IC_{50}$ requise)*

---

## 1. Scores & contacts 3D (AutoDock Vina 1.2.7 ensemble)

- **Affinité consensus (ensemble 2 conformations)** : **`-9,922 kcal/mol`** (seuil cible Q25 : `-9,74 kcal/mol`)
  - Conformation 1 (`9PFL` avec `NAD`) : **`-10,022 kcal/mol`**
  - Conformation 2 (`9PFM` avec `NAD`) : **`-9,823 kcal/mol`**
- **Nouveauté structurale** : Tanimoto max vs inhibiteurs `15-PGDH` connus = **`0,2987`** (`< 0,40`)
- **Profil physico-chimique** : **`QED = 0,8235`** (`MW = 383,5`, `cLogP = 3,39`, 0 alerte PAINS)
- **Contacts 3D dans la poche catalytique** : **`14`** résidus en contact (`1` contact polaire), incluant **`NAD302_A`**, **`SER138_A`**, `GLN148_A`, `GLY184_A`, `LEU139_A`, `MET143_A`, `MET213_A`, `PHE185_A`, `PRO183_A`, `THR246_A`.

---

## 2. Revue bibliographique PubMed & ChEMBL

*(Données issues de **PubMed** / NCBI E-utilities et de la base **ChEMBL** — consulter les conditions d'utilisation PubMed et ChEMBL avant toute réutilisation commerciale.)*

- **Lien direct `losmapimod` ↔ `15-PGDH` (`HPGD`) sur PubMed** : **0 publication trouvée** → hypothèse de repositionnement **totalement inédite** sur la cible `15-PGDH`.
- **Mécanisme et historique clinique (ChEMBL `CHEMBL1088752`)** :
  - Inhibiteur direct de **p38α** (`CHEMBL260`) et **p38β** MAPK.
  - Évalué en **Phase 3** dans le syndrome coronarien aigu / maladies cardiovasculaires, en Phase 2 dans la douleur neuropathique et dans la dystrophie musculaire facio-scapulo-humérale (FSHD).
  - **`0` alerte `drug_warning` critique** enregistrée dans la table `drug_warning` de ChEMBL.
- **Pertinence musculaire / sénescence documentée sur PubMed** :
  - **Cardioprotection & sénescence** : atténue la sénescence cellulaire et l'inflammation liées au stress p38 MAPK dans un modèle de cardiotoxicité à la doxorubicine (2024) — https://pubmed.ncbi.nlm.nih.gov/39146767/
  - **Essais cliniques musculaires (FSHD)** : essais ReDUX4 Phase 2b (2024), pilote ouvert (2024), revue récente (2025) et étude de Phase 3 REACH (2026) documentant la tolérance et les critères fonctionnels musculaires chez l'humain — https://pubmed.ncbi.nlm.nih.gov/38631764/ , https://pubmed.ncbi.nlm.nih.gov/38959779/ , https://pubmed.ncbi.nlm.nih.gov/40580827/ , https://pubmed.ncbi.nlm.nih.gov/41649965/

---

## 3. Justification du verdict (`PROMISING_NOVEL`)

1. **Aucune toxicité majeure de type chimiothérapie, corticoïde ou ablation hormonale** : molécule orale avec profil pharmacologique propre (`QED = 0,8235`) et large expérience clinique humaine (essais cardiovasculaires et FSHD).
2. **Nouveauté sur `15-PGDH`** : aucun article PubMed ne relie le losmapimod à `15-PGDH`/`HPGD`. S'il inhibe réellement `15-PGDH` à concentration sub-micromolaire en plus de son effet anti-inflammatoire p38, ce double mécanisme serait scientifiquement très intéressant pour la régénération musculaire.
3. **Prudence requise** : il s'agit pour l'instant d'une **prédiction *in silico*** ; en particulier, son passage ou non en dose compatible avec la fenêtre plasmatique humaine (typiquement ~15 mg 2×/j en clinique) reste entièrement à mesurer expérimentalement.

---

## 4. Consensus Multi-IA & Génétique humaine (Open Targets)

- **Boltz-2 (co-folding 3D)** : **`86,6 %`** (`ipTM 0,97`) | **MD `3 × 2 ns` eau explicite (`310 K`)** : **`STABLE_EXPLICIT`** (`2,23 ± 0,12 Å`, `100 %` liaisons H, MM-GBSA `-44,9 kcal/mol`)
- **GNINA v1.3.3 (CNN 3D)** : **`CNNscore = 0,731`** *(devant le témoin nanomolaire `SW033291` à `0,685`)* · `IC50` CNN prédit = **`72,5 nM`** (vs `36,8 nM` pour `SW033291`) · Vina `-8,09 kcal/mol`
- **Chai-1 (co-folding indépendant sans MSA, zéro clash)** : **`aggregate = 0,9414`** (`ipTM = 0,9354`, `pTM = 0,9654`) — pratiquement identique au vrai inhibiteur `1,5 nM` `SW033291` (`0,9463` / `ipTM 0,9403`)
- **Open Targets (`HPGD`, `ENSG00000164120`)** : gène tolérant à une perte partielle (`LoF o/e = 0,97`), preuve génétique humaine directe du contrôle de `PGE2`

---

## 5. Protocole de validation enzymatique 48h ($IC_{50}$)

- **Test recommandé** : dosage fluorométrique/spectrophotométrique sur **15-PGDH humaine recombinante** (suivi de la production de NADH à `340 nm` ou fluorescence `Ex 340 nm / Em 460 nm` à partir de `PGE2` + `NAD+`).
- **Gamme de concentrations** : courbe dose-réponse à **8 points** de **`10 nM` à `100 µM`** en triplicat technique (`DMSO <= 0,5 %`).
- **Contrôles** :
  - Positif : **`SW033291`** (`IC50` attendu nanomolaire) ;
  - Négatif : `DMSO` véhicule ;
  - Contrôle d'interférence optique (fluorescence intrinsèque du composé sans enzyme).
- **Critère d'intérêt biologique** : **`IC50 <= 5 µM`** confirmé sans artefact de précipitation ni d'agrégation colloïdale (test avec `0,01 % Triton X-100`).
- **Référence ChEMBL / commande** : https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1088752
