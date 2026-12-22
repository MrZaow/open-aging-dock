<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL583284 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL583284 -> 15-PGDH (`15pgdh_CHEMBL583284`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Human PK Availability
- **Development Stage (`CHEMBL583284`)**: Preclinical catalog compound (`source=ChEMBL37`, `phase=Catalog`, ChEMBL `max_phase=None`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` mechanisms, `0` drug indications, `0` drug warnings).
- **ClinicalTrials.gov & OpenFDA**: `0` registered clinical trials (`ct_all=0`) and `0` FDA drug labels (OpenFDA `404` not found); EuropePMC direct queries for `CHEMBL583284` and InChIKey `OTPRETHMSRRHTI-UHFFFAOYSA-N` returned `0` hits.
- **Human PK Parameters**: **0 human PK data** — human plasma `Cmax`, unbound fraction (`fu`/PPB), oral bioavailability (`%F`), `t1/2`, and human CSF/BBB concentrations are completely unmeasured.

## 2. RDKit Physicochemical Profile & Structural Alerts
- **RDKit Descriptors (`OTPRETHMSRRHTI-UHFFFAOYSA-N`)**: `MW = 332.36`, `ALogP = 3.18`, `TPSA (PSA) = 68.29 Å²`, `HBD = 1`, `HBA = 4`, `RotB = 4`, `Ro5 violations = 0`, `QED = 0.7966`, formal charge `0` (5-Fluoro-2-methoxy-N-(quinolin-3-yl)benzenesulfonamide).
- **Structural Alerts**: `PAINS = 0`, `Brenk = 0`, `NIH = 0`.

## 3. ChEMBL Bioactivities, PubChem Assays & Safety Check
- **ChEMBL Bioactivities (`3` records, docs `CHEMBL1154612` `PMID:19821572`, `CHEMBL1201862`)**: Inactive (`IC50 > 10,000.0 nM`, `>10 µM`) against human **Alkaline phosphatase, tissue-nonspecific isozyme (`CHEMBL5979`, TNAP)** in two assays and human **GAPDH (`CHEMBL2284`)** (`IC50 > 10,000.0 nM`). Zero `15-PGDH` bioactivity.
- **PubChem (`CID 24178187`)**: `3` assay records (`AID 1227` Inconclusive at `10 µM` GAPDH, `AID 440259` `>10 µM` TNAP); no cytotoxicity or hERG alerts.
- **Literature & PK Gaps**: `PMID:19821572` (2009) profiled only a separate active TNAP lead subcutaneously in rat; `CHEMBL583284` itself has zero human/animal PK (`Cmax`, `%F`, `fu`, `t1/2`) and `0` EuropePMC/CT.gov/OpenFDA hits (`OTPRETHMSRRHTI-UHFFFAOYSA-N`).
- **Target Docking Context**: Docking consensus `-9.776 kcal/mol` (`max_tanimoto = 0.2329`); zero experimental `15-PGDH` bioactivity in ChEMBL.
- **Safety Assessment**: Clean `>10 µM` inactive off-target profile, no cytotoxic/hERG flags, and `0` PAINS/Brenk/NIH alerts.

## 4. Audit Rationale
- **Conclusion**: Clean drug-like catalog sulfonamide (`QED 0.7966`, `0` Ro5, `>10 µM` inactive TNAP/GAPDH) with zero human trials and zero human PK (`Cmax`, `fu`, `%F`, `t1/2`) -> `PK_LOW_EXPOSURE`.