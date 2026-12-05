# Audit IA — `CHEMBL55019` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_CHEMBL55019` (ChEMBL37 · `Catalog`)
- **SMILES** : `Cc1oc(-c2ccccc2)nc1CCCc1ccc(CC2SC(=O)NC2=O)cc1`
- **InChIKey** : `QHTULCIAIDWQKP-UHFFFAOYSA-N` · **PubChem CID** : `14456684`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (pipeline OpenAgingLab)

- **Cible** : `15pgdh` (`CHEMBL1293255`, `9PFL`/`9PFM`, cutoff `-9.74 kcal/mol`).
- **Score consensus** : **`-10.282 kcal/mol`** (`-10.634` / `-9.929` kcal/mol, dispersion `0.705 kcal/mol`).
- **Contacts de poche** : `17` contacts dont `2` polaires (`GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, PRO183_A`).
- **MD GPU** : non executee (`null`). Tanimoto max `0.24`.

## 2. Proprietes physicochimiques et alertes structurales (ChEMBL / PubChem)

| Descripteur | Valeur ChEMBL | Valeur PubChem |
|---|---|---|
| Formule / MW | `C23H22N2O3S` / `406.51` | `406.5` |
| Lipophilie (`ALogP` / `XLogP`) | `4.72` | `5.1` |
| `TPSA` / `RotB` | `72.20 A^2` / `7` | `97.5 A^2` / `7` |
| `HBD / HBA` / `QED` | `1 / 5 / 0.61` | `1 / 5` |
| Alertes structurales ChEMBL | **`1` alerte** : `thioester` (Dundee, noyau TZD `SC=O`) | — |

## 3. Pharmacologie connue et serie Darglitazone / PPARgamma (ChEMBL / PubChem live)

L'interrogation de ChEMBL (`/activity.json` et cousins `>=70%`) et PubChem (`CID 14456684`) rattache directement cette **thiazolidinedione (TZD)** a **PMID `1588563`** (*J Med Chem* 1992, `CHEMBL1126043` — *Novel thiazolidine-2,4-diones as potent euglycemic agents*) :

- **Activite directe de `CHEMBL55019`** : normalisation glycemique in vivo chez la souris diabetique `ob/ob` de **`37.0%` a `0.5 mg/kg`** par voie orale (`AID 123045`).
- **Analogue direct `CHEMBL59132` (`78.9%` sim., espaceur ethoxy)** : super-agoniste **PPARgamma humain (`CHEMBL235`)** a puissance nanomolaire : **`Ki = 4.266 nM`** (`pChEMBL 8.37`), **`EC50 = 3.162 nM`** (`pChEMBL 8.50`, `CHEMBL1131422`), **`EC50 = 8.0 nM`** / `IC50 = 14.0 nM` (`CHEMBL1134506`), et accumulation de triglycerides en adipocytes `3T3-L1` a **`EC50 = 0.45 nM`** (`pChEMBL 9.35`, `CHEMBL1131234`), avec `ED25 = 0.05 mg/kg/j` in vivo.
- **Analogue clinique `CHEMBL55624` (`DARGLITAZONE`, `76.3%` sim., Phase 2)** et `CHEMBL54920` (`71.7%` sim., `84%` normalisation glycemique a `0.5 mg/kg`).

## 4. Justification du verdict (`REJECTED_CLINICAL_SAFETY`)

1. **Serie super-agoniste PPARgamma nanomolaire (`<5 nM` sur analogue `78.9%` et forte puissance orale `0.5 mg/kg`)** : les glitazones (TZD) de la serie Darglitazone provoquent retention hydrosodee, oedemes peripheriques, decompensation d'insuffisance cardiaque, hepatotoxicite potentielle et **osteopenie / adipogenese medullaire**, ce qui est cliniquement incompatible avec une therapie chronique de regeneration musculo-squelettique chez le sujet age.
2. **Alerte `thioester` (Dundee) sur l'anneau TZD racemique** et lipophilie elevee (`ALogP 4.72` / `XLogP 5.1`, `RotB 7`) sans validation MD.

**Conclusion** : Rejet pour securite clinique liee a la pharmacologie PPARgamma TZD a haute puissance.