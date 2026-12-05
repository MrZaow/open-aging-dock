# Audit IA — `CHEMBL35997` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_CHEMBL35997` (ChEMBL37 · `Catalog`)
- **SMILES** : `O=C(O)c1ccc(C(=O)c2ccc(C(=O)c3ccc(C(=O)O)cc3)cc2)cc1`
- **InChIKey** : `NQTSEFRXDSPIJI-UHFFFAOYSA-N` · **PubChem CID** : `220047`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage et dynamique moleculaire (pipeline OpenAgingLab)

- **Cible** : `15pgdh` (`CHEMBL1293255`, `9PFL`/`9PFM`, cutoff `-9.74 kcal/mol`).
- **Score consensus** : **`-10.274 kcal/mol`** (`-10.324` / `-10.225` kcal/mol, dispersion **`0.099 kcal/mol`**).
- **Contacts de poche** : `18` contacts dont **`6` polaires** (`ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`).
- **MD GPU** : **`STABLE_BINDER`**, RMSD moyen `2.099 A`, energie d'interaction **`-36.03 kcal/mol`**.
- **Nouveaute** : Tanimoto max `0.1957`.

## 2. Proprietes physicochimiques et alertes structurales (ChEMBL / PubChem)

| Descripteur | Valeur ChEMBL | Valeur PubChem |
|---|---|---|
| Formule / MW | `C22H14O6` / `374.35` | `374.3` |
| Lipophilie (`ALogP` / `XLogP`) | `3.55` | `4.7` |
| `TPSA` / `RotB` | **`108.74 A^2`** / `6` | `109 A^2` / `6` |
| `HBD / HBA` / `QED` | `2 / 4 / 0.64` | `2 / 6` |
| Alertes structurales ChEMBL | **`1` alerte** : `Ketone` (MLSMR, double benzophenone) | — |

## 3. Bioactivites et analogues proches (ChEMBL / PubChem live)

L'interrogation de ChEMBL (`/activity.json`) et PubChem (`CID 220047`, `67` lignes d'essais) montre :
- **Steroid 5-alpha-reductase type 2 humaine (`SRD5A2`, `CHEMBL1856`)** : **`Ki = 1000.0 nM`** (`1.0 uM`, `pChEMBL 6.00`, cellules CHO, **PMID `7837223`**, *J Med Chem* 1995, `CHEMBL1128677`, `AID 207450`). L'analogue monocarboxylique `CHEMBL37660` (`83.3%` sim.) atteint **`Ki = 40.0 nM`** (`pChEMBL 7.40`) sur `SRD5A2`.
- **Recepteur FXR murin** (`CHEMBL5343`, **PMID `22018919`**) : teste jusqu'a `100 uM` (`CHEMBL1926508`).
- **Criblages NCI-60 et levure anticancereuse (PubChem)** : **Inactif** sur de nombreuses lignees tumorales humaines (dont `NCI-H23`, `NCI-H460`, `A549`, `COLO 205`) et souches de reparation de l'ADN (`rad50`, `mec2-1`, `sgs1`, `bub3`, `mlh1`).

## 4. Justification du verdict (`UNCERTAIN_NEEDS_DATA`)

Ce candidat possede des atouts biophysiques rares dans la file : `STABLE_BINDER` en MD (`2.099 A`, `-36.03 kcal/mol`), `6` contacts polaires incluant `NAD302_A` et `ASN95_A`, faible dispersion (`0.099 kcal/mol`), restriction peripherique (`TPSA 108.7 A^2`, di-acide) et absence de cytotoxicite dans le panel NCI-60. Neanmoins, trois points limitent le passage direct en `PROMISING_NOVEL` :
1. **Inhibition micromolaire de la 5-alpha-reductase humaine type 2 (`Ki = 1.0 uM`, et `40 nM` sur analogue proche)** : la suppression de la dihydrotestosterone est contre-productive pour le maintien de la masse musculaire chez le sujet age.
2. **Dicarboxylate symetrique et double cetone diarylique** (`Ketone` MLSMR) : double charge negative a pH 7.4 limitant la permeabilite membranaire/absorption orale et photoreactivite potentielle des benzophenones.
3. **Absence de mesure experimentale sur `15-PGDH`**.

**Recommandation** : Tester l'inhibition enzymatique `15-PGDH` et verifier la selectivite vis-a-vis de `SRD5A2` (ou explorer des analogues mono-acides / bioisosteres sans benzophenone).