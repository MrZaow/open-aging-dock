# Audit IA — `CHEMBL55722` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_CHEMBL55722` (ChEMBL37 · `Catalog`)
- **SMILES** : `N#Cc1ccc2[nH]cc([C@H]3CC[C@H](N4CCCCC4)CC3)c2c1`
- **InChIKey** : `YZKLJGLONSPZAX-QAQDUYKDSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (pipeline OpenAgingLab)

- **Cible** : `15pgdh` (`CHEMBL1293255`, `9PFL`/`9PFM`, cutoff `-9.74 kcal/mol`).
- **Score consensus** : **`-10.267 kcal/mol`** (`-10.529` / `-10.004` kcal/mol, dispersion `0.525 kcal/mol`).
- **Contacts de poche** : `13` contacts dont `2` polaires (`ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, MET143_A, NAD302_A, PHE185_A, SER138_A`).
- **MD GPU** : non executee (`null`). Tanimoto max `0.2647`.

## 2. Proprietes physicochimiques et alertes structurales (ChEMBL)

| Descripteur | Valeur ChEMBL |
|---|---|
| Formule / MW | `C20H25N3` / `307.44` |
| Lipophilie (`ALogP`) | `4.55` |
| `TPSA` / `RotB` | **`42.82 A^2`** / `2` |
| `HBD / HBA` / `QED` | `1 / 2 / 0.88` |
| Alertes structurales ChEMBL | **`0`** |

La faible `TPSA` (`42.82 A^2`), la lipophilie (`ALogP 4.55`) et l'amine tertiaire basique (piperidine) definissent un profil hautement penetrant dans le systeme nerveux central (SNC).

## 3. Pharmacologie connue : serie SSRI SERT nanomolaire (ChEMBL live)

L'interrogation de ChEMBL (`/activity.json` et cousins `>=70%`) identifie cette indolylcyclohexylamine dans **PMID `11459653`** (*Bioorg Med Chem Lett* 2001, `CHEMBL1134143` — *Studies towards the next generation of antidepressants. Part 1: Indolylcyclohexylamines as potent serotonin reuptake inhibitors*) :

- **Transporteur de la serotonine (`SERT`, *Rattus norvegicus*, `CHEMBL313`)** : **`Ki = 152.0 nM`** (`pChEMBL 6.82`), avec `0%` sur `5-HT1A` et `14%` a `1 uM` sur recepteur alpha-1 adrenergique.
- **Diastereoisomere `CHEMBL418093` (similarite 2D `100%`)** : **`Ki = 22.0 nM`** (`pChEMBL 7.66`) sur SERT (`CHEMBL313`, **PMID `11459653`**).
- **Analogues directs sur SERT humain (`SLC6A4`, `CHEMBL228`, `CHEMBL1275372`)** : `CHEMBL1277049` (`84.4%` sim.) **`IC50 = 3.0 nM`** (`pChEMBL 8.52`) et `CHEMBL1277050` (`86.7%` sim.) **`IC50 = 65.0 nM`** (`pChEMBL 7.19`).

## 4. Justification du verdict (`REJECTED_CLINICAL_SAFETY`)

1. **Serie inhibitrice puissante du transporteur de la serotonine (SSRI SNC, `3–152 nM`)** : `CHEMBL55722` (`Ki = 152 nM`), son diastereoisomere (`Ki = 22 nM`) et ses homologues (`IC50 = 3 nM` et `65 nM` sur SERT humain) forment une classe d'antidepresseurs SNC a forte penetration cerebrale (`TPSA 42.8 A^2`, amine basique). Une activite serotonergique centrale et plaquettaire puissante entraine des risques majeurs chez les patients ages (syndrome serotoninergique, hyponatremie, saignements digestifs, interactions medicamenteuses) incompatibles avec une indication peripherique sur `15-PGDH`.
2. **Ancrage polaire limite (`2` contacts polaires)** et absence de validation MD ou experimentale sur `15-PGDH`.

**Conclusion** : Rejet pour hors-cible serotonergique SNC (SERT) nanomolaire.