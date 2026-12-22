<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL17818 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL17818 -> 15-PGDH (`15pgdh_CHEMBL17818`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Human PK Availability
- **Development Stage (`CHEMBL17818`)**: Preclinical catalog compound (`source=ChEMBL37`, `phase=Catalog`, ChEMBL `max_phase=None`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` mechanisms, `0` drug indications, `0` drug warnings).
- **ClinicalTrials.gov & OpenFDA**: `0` registered clinical trials (`ct_all=0`) and `0` FDA drug labels (OpenFDA `404` not found); EuropePMC direct queries for `CHEMBL17818` and InChIKey `JJXHXICQNSSQHO-UHFFFAOYSA-N` returned `0` hits.
- **Human PK Parameters**: **0 human PK data** — human plasma `Cmax`, unbound fraction (`fu`/PPB), oral bioavailability (`%F`), `t1/2`, and human CSF/BBB concentrations are completely unmeasured.

## 2. RDKit Physicochemical Profile & Structural Alerts
- **RDKit Descriptors (`JJXHXICQNSSQHO-UHFFFAOYSA-N`)**: `MW = 341.43`, `ALogP = 4.18`, `TPSA (PSA) = 55.40 Å²`, `HBD = 1`, `HBA = 3`, `RotB = 6`, `Ro5 violations = 0`, `QED = 0.7316`, formal charge `0` (N-(3-(Naphthalen-2-ylmethoxy)phenyl)ethanesulfonamide).
- **Structural Alerts**: `PAINS = 0`, `Brenk = 0`, `NIH = 0`.

## 3. ChEMBL Bioactivities, PubChem Assays & Safety Check
- **ChEMBL Bioactivities (`1` record, doc `CHEMBL1124479`, `PMID:2498516`)**: Mild `42.0%` inhibition of LTD4-induced bronchoconstriction in guinea pig at `50 mg/kg` intraduodenally (mapped to human **CysLT `CHEMBL2094254`**). Zero `15-PGDH` bioactivity.
- **PubChem (`CID 13912279`)**: `2` duplicate ChEMBL-imported rows (`AID 76253`); no hERG or cytotoxicity screens.
- **Literature & PK Gaps**: `PMID:2498516` (1989) did not advance `CHEMBL17818` to PK studies; zero human/animal `Cmax`, `%F`, `fu`, or `t1/2`, and `0` EuropePMC/CT.gov/OpenFDA hits (`JJXHXICQNSSQHO-UHFFFAOYSA-N`).
- **Target Docking Context**: Docking consensus `-9.832 kcal/mol` (`max_tanimoto = 0.2344`); zero experimental `15-PGDH` bioactivity in ChEMBL.
- **Safety Assessment**: No <1 µM off-targets, no cytotoxic/hERG flags, and `0` PAINS/Brenk/NIH alerts.

## 4. Audit Rationale
- **Conclusion**: Preclinical sulfonamide catalog compound with weak `50 mg/kg` i.d. guinea-pig activity and zero human PK (`Cmax`, `fu`, `%F`, `t1/2`) -> `PK_LOW_EXPOSURE`.