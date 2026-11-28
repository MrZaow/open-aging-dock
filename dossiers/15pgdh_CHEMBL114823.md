# Dossier d'audit IA — `CHEMBL114823` sur `15-PGDH` (`HPGD`)

- **Identifiant interne** : `15pgdh_CHEMBL114823`
- **Cible** : `15-PGDH` (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
- **Molécule** : `CHEMBL114823` (Catalogue ChEMBL 37 — oxindole–propargyl–benzylpipéridine)
- **Statut clinique connu** : Préclinique (`Catalog`, aucune donnée clinique humaine)
- **Verdict d'audit IA** : **`PROMISING_NOVEL`** *(meilleure stabilité MD GPU 37 °C du lot à **`0,920 Å`**, **`QED = 0,8415`** et `0` PAINS — excellente tête de série préclinique à tester in vitro avec contre-crible NMDA)*

---

## 1. Scores & contacts 3D (AutoDock Vina 1.2.7 ensemble)

- **Affinité consensus (ensemble 2 conformations)** : **`-11,168 kcal/mol`** (seuil cible Q25 : `-9,74 kcal/mol`)
  - Conformation 1 (`9PFL` avec `NAD`) : **`-11,322 kcal/mol`**
  - Conformation 2 (`9PFM` avec `NAD`) : **`-11,014 kcal/mol`**
- **Nouveauté structurale** : Tanimoto max vs inhibiteurs `15-PGDH` connus = **`0,1974`** (`< 0,40`)
- **Profil physico-chimique** : **`QED = 0,8415`** (`MW = 358,49`, `cLogP = 3,88`, `TPSA = 32,34 Å²`, `HBD = 1`, `HBA = 2`, `RotB = 4`, `0` alerte PAINS)
- **Contacts 3D dans la poche catalytique (`9PFL`)** : **`16`** résidus en contact (`1` contact polaire), incluant **`NAD302_A`**, `ALA140_A`, `ASN95_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `LEU191_A`, `PHE185_A`.

---

## 2. Validation GPU par Dynamique Moléculaire (OpenMM 37 °C)

- **Plateforme** : `OpenCL (NVIDIA GeForce RTX 3060)` · conformation **`9PFL`** · **`50,0 ps`** à **`310 K`**
- **Verdict physique** : **`STABLE_BINDER`**
- **RMSD moyen** : **`0,920 Å`** (final `1,408 Å`, max **`1,408 Å`** — quasiment immobile dans la poche à 37 °C)
- **Persistance des contacts poche** : **`100,0 %`** (**`18,7`** contacts moyens/frame)

---

## 3. Revue bibliographique PubMed & ChEMBL

*(Données issues de **PubMed** / NCBI E-utilities et de **ChEMBL**.)*

- **Lien direct `CHEMBL114823` ↔ `15-PGDH` (`HPGD`) sur PubMed** : **`0` publication trouvée** (`0` article indexé).
- **Activité biologique connue dans ChEMBL (`CHEMBL114823`)** :
  - Série dérivée publiée sur le récepteur `Glutamate receptor ionotropic, NMDA 1` (`CHEMBL2015`, doc `CHEMBL1133639`) :
    - `IC50 = 320 nM` (essai principal)
    - `IC50 = 52 000 nM` et `> 100 000 nM` sur les deux autres sous-ensembles d'essais de la même étude
  - **`0` alerte `drug_warning`** (composé préclinique).

---

## 4. Justification du verdict (`PROMISING_NOVEL`)

1. **Couple score + dynamique moléculaire exceptionnel** : parmi les 20 molécules passées sur RTX 3060, `CHEMBL114823` affiche l'une des trajectoires les plus stables (`RMSD moyen = 0,920 Å`, `max = 1,408 Å`, `18,7` contacts/frame) tout en gardant un score Vina très élevé (`-11,168 kcal/mol`) et le meilleur **`QED` (`0,8415`)** de sa tranche de score.
2. **Proximité rationnelle avec `CHEMBL114536`** : même squelette propargyl-benzylpipéridine optimisé avec un motif oxindole au lieu du benzotriazole, mais avec une sélectivité NMDA apparente légèrement meilleure (`320 nM` vs `220 nM`). Les deux offrent une paire structure-activité idéale pour tester le cœur pharmacophorique sur `15-PGDH`.
3. **Points de vigilance pour la suite** : vérifier l'inhibition enzymatique `15-PGDH` en tube avant tout développement ; en cas de hit confirmé (`IC50 <= 1 µM`), moduler l'alcyne interne et augmenter le `TPSA` (`32,34 Å²`) pour limiter la pénétration cérébrale et écarter l'activité NMDA résiduelle.

---

## 5. Protocole de validation enzymatique 48h ($IC_{50}$)

- **Test recommandé** : dosage fluorométrique sur **15-PGDH humaine recombinante** (`PGE2` + `NAD+`, suivi NADH en présence de `0,01 % Triton X-100`).
- **Gamme** : courbe `8` points de `10 nM` à `100 µM` en triplicat ; témoin positif **`SW033291`**.
- **Contre-crible** : activité `NMDA` (`CHEMBL2015`) + stabilité microsomale hépatique (lié au motif propargylamine).
- **Référence ChEMBL** : https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL114823
