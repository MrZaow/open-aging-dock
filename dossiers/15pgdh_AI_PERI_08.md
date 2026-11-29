# Dossier d'audit IA — `AI_PERI_08` (Conception IA de novo) sur `15-PGDH` (`HPGD`)

- **Identifiant interne** : `15pgdh_AI_PERI_08`
- **Cible** : `15-PGDH` (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
- **Molécule** : **`AI_PERI_08`** (*acide 4-((1-(5-hydroxy-1H-indole-2-carbonyl)pipéridin-4-yl)méthyl)benzoïque* — conception IA sans alcyne, périphérique non-BHE)
- **SMILES** : `O=C(O)c1ccc(CC2CCN(C(=O)c3cc4c(O)cccc4[nH]3)CC2)cc1`
- **Statut clinique connu** : Molécule conçue *de novo* par l'Agent IA (`AI De Novo`, non indexée comme inhibiteur `15-PGDH`)
- **Verdict d'audit IA** : **`PROMISING_NOVEL`** *(design rationnel réussi : **supprime l'alcyne réactif** des hits NMDA, ajoute un **carboxyle `para-COOH` ionisé à pH 7,4 (`TPSA = 93,63 Å²`)** bloquant le passage cérébral, score **`-10,974 kcal/mol`** et **`STABLE_BINDER` `1,224 Å`** en GPU MD 37 °C)*

---

## 1. Rationnel de chimie médicinale IA

Les meilleurs hits du criblage ChEMBL (`CHEMBL114536`, `CHEMBL114823`, `CHEMBL124873`) partageaient un défaut majeur : une activité parasite sur le récepteur cérébral **NMDA NR2B** et, pour les deux premiers, un motif propargylamine (alcyne) sensible métaboliquement.
`AI_PERI_08` corrige les trois points sur le même squelette :
1. **Suppression de l'alcyne** → remplacé par un lien **amide rigide (`C(=O)N`)** plus propre chimiquement et synthétiquement (couplage peptidique standard).
2. **Restriction périphérique non-BHE** → ajout d'un acide carboxylique **`para-COOH`** (`TPSA` porté à **`93,63 Å²`**, forme carboxylate anionique à pH physiologique, pénétration cérébrale très improbable).
3. **Renforcement du réseau polaire** → cœur **5-hydroxyindole-2-carboxamide** conservant les liaisons hydrogène catalytiques.

*(Note : nos deux premiers prototypes `AI_PERI_01` et `AI_PERI_02` avec le linker propargyl avaient passé Vina `-10,1` kcal/mol mais ont été recalés par la physique GPU à `5,1–5,5 Å` (`UNSTABLE_EJECTED`) ; remplacer le linker par l'amide 5-hydroxyindole dans `AI_PERI_08` a rétabli une stabilité exemplaire à `1,224 Å`.)*

---

## 2. Scores & contacts 3D (AutoDock Vina 1.2.7 ensemble, vérifié par `verify_candidate.py`)

- **Affinité consensus (ensemble 2 conformations)** : **`-10,974 kcal/mol`** (très largement sous le seuil Q25 de `-9,74 kcal/mol`)
  - Conformation 1 (`9PFL` avec `NAD`) : **`-11,183 kcal/mol`**
  - Conformation 2 (`9PFM` avec `NAD`) : **`-10,765 kcal/mol`**
- **Nouveauté structurale** : Tanimoto max vs inhibiteurs `15-PGDH` connus = **`0,2564`** (`< 0,40`)
- **Profil physico-chimique** : `QED = 0,6457` (`MW = 378,43`, `cLogP = 3,67`, **`TPSA = 93,63 Å²`**, `RotB = 4`, **`0` alerte PAINS**)
- **Contacts 3D dans la poche catalytique (`9PFL`)** : **`15`** résidus en contact (**`4`** contacts polaires), incluant **`NAD302_A`**, `ALA140_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `MET143_A`, `PHE185_A`, `PRO183_A`.

---

## 3. Validation GPU par Dynamique Moléculaire (OpenMM 37 °C)

- **Plateforme** : `OpenCL (NVIDIA GeForce RTX 3060)` · conformation **`9PFL`** · **`50,0 ps`** à **`310 K`**
- **Verdict physique** : **`STABLE_BINDER`**
- **RMSD moyen** : **`1,224 Å`** (final **`1,256 Å`**, max `2,490 Å`)
- **Persistance des contacts poche** : **`100,0 %`** (**`17,6`** contacts moyens/frame)

---

## 4. Synthèse & protocole de validation ($IC_{50}$)

- **Synthèse courte** : couplage amide standard en 1 étape entre l'**acide 5-hydroxy-1H-indole-2-carboxylique** et l'**ester méthylique du 4-(pipéridin-4-ylméthyl)benzoate**, suivi d'une saponification douce (`LiOH`).
- **Test enzymatique recommandé** : dosage fluorométrique sur **15-PGDH humaine recombinante** (`8` points `10 nM–100 µM`, témoin positif **`SW033291`**) + contre-crible **NMDA `GRIN1/GRIN2B`** pour confirmer la disparition de l'effet hors-cible central.
