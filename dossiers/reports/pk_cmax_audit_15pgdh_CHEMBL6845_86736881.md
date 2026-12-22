<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL6845 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL6845 -> 15-PGDH (`15pgdh_CHEMBL6845`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Human PK Availability
- **Development Stage (`CHEMBL6845`)**: Preclinical catalog compound (`source=ChEMBL37`, `phase=Catalog`, ChEMBL `max_phase=None`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` mechanisms, `0` drug indications, `0` drug warnings).
- **ClinicalTrials.gov & OpenFDA**: `0` registered clinical trials (`ct_all=0`) and `0` FDA drug labels (OpenFDA `404` not found); EuropePMC direct queries for `CHEMBL6845` and InChIKey `UKYBKKOFPSUPFF-MDWZMJQESA-N` returned `0` hits.
- **Human PK Parameters**: **0 human PK data** — human plasma `Cmax`, unbound fraction (`fu`/PPB), oral bioavailability (`%F`), `t1/2`, and human CSF/BBB concentrations are completely unmeasured.

## 2. RDKit Physicochemical Profile & Structural Alerts
- **RDKit Descriptors (`UKYBKKOFPSUPFF-MDWZMJQESA-N`)**: `MW = 339.35`, `ALogP = 2.21`, `TPSA (PSA) = 90.12 Å²`, `HBD = 1`, `HBA = 5`, `RotB = 6`, `Ro5 violations = 0`, `QED = 0.7434`, formal charge `0` (1,2,4-Oxadiazolidine-3,5-dione pyridylmethoxy-aryl).
- **Structural Alerts**: `PAINS = 0`, `Brenk = 0`, `NIH = 0`.

## 3. ChEMBL Bioactivities, PubChem Assays & Safety Check
- **ChEMBL Bioactivities (`3` records, docs `CHEMBL1132971` `PMID:10715163`, `CHEMBL1147467` `PMID:15177456`)**: Weak inhibition of human **PTP1B (`CHEMBL335`)** (`IC50 = 9,000.0 nM`, `9.0 µM`, `pChEMBL = 5.05`), rat **PTP1B (`CHEMBL2371`)** (`5.0%` at `50 µM`), and human **Tissue-type plasminogen activator / PAI-1 (`CHEMBL1873`)** (`IC50 = 24,000.0 nM`, `24.0 µM`, `pChEMBL = 4.62`). Zero `15-PGDH` bioactivity.
- **PubChem (`CID 10521037`)**: `3` ChEMBL-imported records (`AID 157210`, `164297` `9 µM`, `AID 210742` `24 µM`); no cytotoxicity or hERG screens.
- **Literature & PK Gaps**: Neither `PMID:10715163` (2000) nor `PMID:15177456` (2004) reports PK for `CHEMBL6845`; zero human PK (`Cmax`, `%F`, `fu`, `t1/2`) and `0` EuropePMC/CT.gov/OpenFDA hits (`UKYBKKOFPSUPFF-MDWZMJQESA-N`).
- **Target Docking Context**: Docking consensus `-9.914 kcal/mol` (`max_tanimoto = 0.2564`); zero experimental `15-PGDH` bioactivity in ChEMBL.
- **Safety Assessment**: No <1 µM off-targets (`≥9 µM` PTP1B/tPA only), no cytotoxic/hERG flags, and `0` PAINS/Brenk/NIH alerts.

## 4. Audit Rationale
- **Conclusion**: Preclinical carboxylic-acid bioisostere with zero human trials and zero human PK (`Cmax`, `fu`, `%F`, `t1/2`) -> `PK_LOW_EXPOSURE`.