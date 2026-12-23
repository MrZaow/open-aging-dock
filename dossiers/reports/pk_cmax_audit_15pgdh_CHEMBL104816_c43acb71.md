<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL104816 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL104816` -> `15pgdh` (`15pgdh_CHEMBL104816`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Absence of Human PK Evidence
- **Catalog / Preclinical Identity**: `CHEMBL104816` (`PubChem CID 489327`, `(5R)-3-[2-(3-chlorophenyl)-4-(4-phenylpiperidin-1-yl)butyl]-5-methylimidazolidine-2,4-dione`, `InChIKey RYWMKHFUOARCRL-ZZWBGTBQSA-N`) is a preclinical hydantoin screening analog (`max_phase=None`, `oral=false`).
- **ClinicalTrials.gov, OpenFDA & EuropePMC**: ClinicalTrials.gov v2 returned `0` studies, OpenFDA returned `404 Not Found`, and EuropePMC ID/InChIKey search returned `0` hits (`1` ChEMBL paper `PMID:11720851`).
- **Human PK Parameters**: `0` human trials, `0` oral `%F`, `0` human `Cmax`, `0` `fu`, and `0` `t1/2` data.

## 2. RDKit Physicochemical & Structural Alert Profile
- **RDKit Descriptors**: `MW 439.99`, `ALogP 4.63`, `TPSA 52.65 Å²`, `HBD 1`, `HBA 3`, `RotB 7`, `0` Ro5 violations, `QED 0.6395`, `Fsp3 0.440`.
- **Structural Alerts**: `PAINS = 0`, `CHEMBL_Glaxo = 0`; carries `BRENK: ["hydantoin"]` and `CHEMBL_Dundee: ["hydantoin"]` (non-reactive cyclic urea scaffold flag).

## 3. ChEMBL Bioactivity & Off-Target Assessment
- **ChEMBL (`CHEMBL104816`)**: `1` direct record (`doc=CHEMBL1133866`, `PMID:11720851`): weak human **CCR5 (`CHEMBL274`)** `[125I]-MIP-1alpha` displacement (**`43.0%` inhibition at `10 µM`** in CHO cells; zero nM IC50). Zero `15-PGDH`, cytotoxicity, or `hERG` data (docking `-10.753 kcal/mol`).
- **Audit Conclusion**: Preclinical catalog molecule lacking potent off-targets (`<50%` at `10 µM`), cytotoxicity, or reactive warheads, with `0` human PK/Cmax/fu/%F data, warrants `PK_LOW_EXPOSURE`.