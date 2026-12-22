<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL18546 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL18546 -> 15-PGDH (`15pgdh_CHEMBL18546`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Human PK Availability
- **Development Stage (`CHEMBL18546`)**: Preclinical catalog compound (`source=ChEMBL37`, `phase=Catalog`, ChEMBL `max_phase=None`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` mechanisms, `0` drug indications, `0` drug warnings).
- **ClinicalTrials.gov & OpenFDA**: `0` registered clinical trials (`ct_all=0`) and `0` FDA drug labels (OpenFDA `404` not found); EuropePMC direct queries for `CHEMBL18546` and InChIKey `DZOOMZBMCVCDDF-UHFFFAOYSA-N` returned `0` hits.
- **Human PK Parameters**: **0 human PK data** — human plasma `Cmax`, unbound fraction (`fu`/PPB), oral bioavailability (`%F`), `t1/2`, and human CSF/BBB concentrations are completely unmeasured.

## 2. RDKit Physicochemical Profile & Structural Alerts
- **RDKit Descriptors (`DZOOMZBMCVCDDF-UHFFFAOYSA-N`)**: `MW = 264.28`, `ALogP = 3.19`, `TPSA (PSA) = 62.22 Å²`, `HBD = 2`, `HBA = 3`, `RotB = 2`, `Ro5 violations = 0`, `QED = 0.7468`, formal charge `0` (2-Oxo-N-phenyl-1,2-dihydroquinoline-3-carboxamide (linomide analog)).
- **Structural Alerts**: `PAINS = 0`, `Brenk = 0`, `NIH = 0`.

## 3. ChEMBL Bioactivities, PubChem Assays & Safety Check
- **ChEMBL Bioactivities (`3` records, doc `CHEMBL1136663`, `PMID:12643940`)**: Weak antiproliferative activity against **HUVEC (`CHEMBL613979`)** (`IC50 = 22,260.0 nM`, `22.26 µM`, `pChEMBL = 4.65`), inactive against **PC-3 (`CHEMBL390`)** prostate cancer cells (`IC50 > 100,000.0 nM`), and inactive in chicken CAM angiogenesis (`ED50 > 100.0 µg/embryo`). Zero `15-PGDH` bioactivity.
- **PubChem (`CID 13163170`)**: `3` ChEMBL-imported records (`AID 52145`, `84809` `22.26 µM`, `AID 156156` `>100 µM`); no hERG or potent cytotoxicity flags.
- **Literature & PK Gaps**: `PMID:12643940` (2003) reports only in vitro/CAM anti-angiogenic SAR; zero human/animal PK (`Cmax`, `%F`, `fu`, `t1/2`) and `0` EuropePMC/CT.gov/OpenFDA hits (`DZOOMZBMCVCDDF-UHFFFAOYSA-N`).
- **Target Docking Context**: Docking consensus `-9.872 kcal/mol` (`max_tanimoto = 0.2203`); zero experimental `15-PGDH` bioactivity in ChEMBL.
- **Safety Assessment**: Weak cellular effect (`HUVEC 22.26 µM`, `PC-3 >100 µM`), no hERG flag, and `0` PAINS/Brenk/NIH alerts.

## 4. Audit Rationale
- **Conclusion**: Compact preclinical linomide analog with zero human trials and zero human PK (`Cmax`, `fu`, `%F`, `t1/2`) -> `PK_LOW_EXPOSURE`.