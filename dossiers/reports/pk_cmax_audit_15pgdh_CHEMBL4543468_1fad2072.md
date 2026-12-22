<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL4543468 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL4543468 -> 15-PGDH (`15pgdh_CHEMBL4543468`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Human PK Availability
- **Development Stage (`CHEMBL4543468`)**: Preclinical catalog compound (`source=ChEMBL37`, `phase=Catalog`, ChEMBL `max_phase=None`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` mechanisms, `0` drug indications, `0` drug warnings).
- **ClinicalTrials.gov & OpenFDA**: `0` registered clinical trials (`ct_all=0`) and `0` FDA drug labels (OpenFDA `404` not found); EuropePMC direct queries for `CHEMBL4543468` and InChIKey `KVKMLLGBBUEMJV-UHFFFAOYSA-N` returned `0` hits.
- **Human PK Parameters**: **0 human PK data** — human plasma `Cmax`, unbound fraction (`fu`/PPB), oral bioavailability (`%F`), `t1/2`, and human CSF/BBB concentrations are completely unmeasured.

## 2. RDKit Physicochemical Profile & Structural Alerts
- **RDKit Descriptors (`KVKMLLGBBUEMJV-UHFFFAOYSA-N`)**: `MW = 342.85`, `ALogP = 4.44`, `TPSA (PSA) = 41.99 Å²`, `HBD = 1`, `HBA = 3`, `RotB = 5`, `Ro5 violations = 0`, `QED = 0.7446`, formal charge `0` (2-Phenylthiazole-4-carboxamide).
- **Structural Alerts**: `PAINS = 0`, `Brenk = 0`, `NIH = 0`.

## 3. ChEMBL Bioactivities, PubChem Assays & Safety Check
- **ChEMBL Bioactivities (`1` record, doc `CHEMBL4354811`, `PMID:31556611`)**: Weak `54.1%` inhibition of **Hypoxia-inducible factor 1-alpha (`CHEMBL4261`)** transcriptional reporter activity at `10 µM` in hypoxia-induced human HCCLM3 cells. Zero `15-PGDH` bioactivity.
- **PubChem (`CID 155510636`)**: `1` record (`AID 1558404`, matching the `10 µM` HIF-1α assay); no Tox21, hERG, or cytotoxicity flags.
- **Literature & PK Gaps**: `PMID:31556611` (2019) advanced analog `30m` (`IC50 = 0.32 µM`, `CC50 > 50 µM`), not `CHEMBL4543468`; EuropePMC/CT.gov/OpenFDA returned `0` hits for `CHEMBL4543468` and InChIKey `KVKMLLGBBUEMJV-UHFFFAOYSA-N`, with zero PK (`Cmax`, `%F`, `fu`, `t1/2`).
- **Target Docking Context**: Docking consensus `-10.035 kcal/mol` (`max_tanimoto = 0.2361`); zero experimental `15-PGDH` bioactivity in ChEMBL.
- **Safety Assessment**: No <1 µM off-targets, no cytotoxic/hERG flags, and `0` PAINS/Brenk/NIH alerts.

## 4. Audit Rationale
- **Conclusion**: Early SAR catalog compound (`54.1%` HIF-1α inhibition at `10 µM`) with zero human trials and zero human PK (`Cmax`, `fu`, `%F`, `t1/2`) -> `PK_LOW_EXPOSURE`.