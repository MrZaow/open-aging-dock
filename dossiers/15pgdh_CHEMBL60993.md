# Audit IA — `CHEMBL60993` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_CHEMBL60993` (ChEMBL37 · `Catalog`)
- **SMILES** : `COc1cc2c3c(c1)C(C(=O)Nc1cc(F)ccc1F)C(=O)N3CCC2`
- **InChIKey** : `APXCOTMRFGDODW-UHFFFAOYSA-N` · **PubChem CID** : `14783941`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (pipeline OpenAgingLab)

- **Cible** : `15pgdh` (`CHEMBL1293255`, `9PFL`/`9PFM`, cutoff `-9.74 kcal/mol`).
- **Score consensus** : **`-10.312 kcal/mol`** (`-10.627` / `-9.998` kcal/mol, dispersion `0.629 kcal/mol`).
- **Contacts de poche** : `15` contacts dont `3` polaires (`ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE210_A, LEU139_A, LEU191_A, MET213_A, NAD302_A, PHE185_A`).
- **MD GPU** : non executee (`null`). Tanimoto max `0.2073`.

## 2. Proprietes physicochimiques et alertes structurales (ChEMBL / PubChem)

| Descripteur | Valeur ChEMBL | Valeur PubChem |
|---|---|---|
| Formule / MW | `C19H16F2N2O3` / `358.34` | `358.3` |
| Lipophilie (`ALogP` / `XLogP`) | `2.99` | `2.6` |
| `TPSA` / `RotB` | `58.64 A^2` / `3` | `58.6 A^2` / `3` |
| `HBD / HBA` / `QED` | `1 / 3 / 0.86` | `1 / 5` |
| Alertes ChEMBL | **`2` alertes** : `beta-keto/anhydride` (Dundee), `Dye 11` (MLSMR) | — |

Le motif tricyclique 1,3-dicarbonyle (beta-ceto-amide) declenche une alerte Dundee `beta-keto/anhydride` associee a une reactivite electrophile / tautomere enolisable et une alerte `Dye 11` (MLSMR).

## 3. Antagonisme mecanistique majeur sur l'axe PGE2 (ChEMBL / PubChem live)

L'interrogation live de ChEMBL (`/activity.json`) et PubChem (`CID 14783941`) identifie ce compose dans **PMID `2113951`** (*J Med Chem* 1990, `CHEMBL1125134` — *1,2-Dihydro-1-oxopyrrolo[3,2,1-kl]phenothiazine-2-carboxamides and congeners, dual cyclooxygenase/5-lipoxygenase inhibitors with antiinflammatory activity*) :

- **Cyclooxygenase / Prostaglandine G/H synthase** (`CHEMBL2095157`, *Rattus norvegicus*, cellules RBL-1) : **`IC50 = 3400.0 nM`** (`3.4 uM`, `pChEMBL 5.47`, `AID 160880`).
- **5-lipoxygenase / ALOX5** (`CHEMBL312`, *Rattus norvegicus*, cellules RBL-1) : **`IC50 = 9300.0 nM`** (`9.3 uM`, `pChEMBL 5.03`, `AID 6824`).

Aucun analogue a `>=70%` dans ChEMBL ni essai clinique repertorie.

## 4. Justification du verdict (`REJECTED_CLINICAL_SAFETY`)

1. **Antagonisme pharmacologique direct du mecanisme `15-PGDH`** : L'objectif therapeutique de l'inhibition de `15-PGDH` en geroscience (Palla et al., *Science* 2021) est de **restaurer et d'elever les taux tissulaires de PGE2** en bloquant son catabolisme. Or `CHEMBL60993` est un **inhibiteur documente de la cyclooxygenase (`IC50 = 3.4 uM`)**, qui **supprime la biosynthese de novo de PGE2** en amont (en plus d'inhiber la 5-LOX a `9.3 uM`). Administrer un inhibiteur COX pour restaurer la PGE2 constitue une contradiction mecanistique directe, exposee de surcroit aux toxicites classiques des inhibiteurs COX (gastro-intestinales, renales et cardiovasculaires).
2. **Alerte structurale Dundee (`beta-keto/anhydride`)** : Risque de reactivite chimique, d'instabilite hydrolytique/metabolique et d'interference de criblage.

**Conclusion** : Rejet definitif pour antagonisme sur la voie PGE2 et alerte structurale reactive.