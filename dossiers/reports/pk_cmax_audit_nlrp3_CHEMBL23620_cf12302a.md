<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL23620 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL23620 -> NLRP3 (`nlrp3_CHEMBL23620`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Human PK Availability
- **Development Stage (`CHEMBL23620`)**: Preclinical catalog compound (`source=ChEMBL37`, `phase=Catalog`, ChEMBL `max_phase=None`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` mechanisms, `0` drug indications, `0` drug warnings).
- **ClinicalTrials.gov & OpenFDA**: `0` registered clinical trials (`ct_all=0`) and `0` FDA drug labels (OpenFDA `404` not found); EuropePMC direct queries for `CHEMBL23620` and InChIKey `AENGNZMXXWOIGO-UHFFFAOYSA-N` returned `0` hits.
- **Human PK Parameters**: **0 human PK data** — human plasma `Cmax`, unbound fraction (`fu`/PPB), oral bioavailability (`%F`), `t1/2`, and human CSF/BBB concentrations are completely unmeasured.

## 2. RDKit Physicochemical Profile & Structural Alerts
- **RDKit Descriptors (`AENGNZMXXWOIGO-UHFFFAOYSA-N`)**: `MW = 389.46`, `ALogP = 2.50`, `TPSA (PSA) = 63.57 Å²`, `HBD = 1`, `HBA = 4`, `RotB = 1`, `Ro5 violations = 0`, `QED = 0.6947`, formal charge `0` (Pentacyclic carbazolone morpholine amide).
- **Structural Alerts**: `PAINS = 0`, `Brenk = 0`, `NIH = 0`.

## 3. ChEMBL Bioactivities, PubChem Assays & Safety Check
- **ChEMBL Bioactivities (`12` records, doc `CHEMBL1135887`, `PMID:11881995`)**: Weak allosteric affinity across human muscarinic receptors (`~6.2–269 µM`): **M1 (`CHEMBL216`)** `log 1/M = 5.1` (free) / `4.7` (NMS-liganded), **M2 (`CHEMBL211`)** `log 1/M = 4.71` / `5.21` (`~6.2 µM`, cooperativity `>3.0`), **M3 (`CHEMBL245`)** `log 1/M = 4.45` / `3.57` (`~35.5–269 µM`), and **M4 (`CHEMBL1821`)** `log 1/M = 5.14` / `4.54`. Zero `NLRP3` bioactivity.
- **PubChem (`CID 11090400`)**: `12` ChEMBL-imported muscarinic assay records (`AID 140916–142538`); no hERG or cytotoxicity flags.
- **Literature & PK Gaps**: `PMID:11881995` (2002) reports radioligand/off-rate assays only; zero animal/human PK (`Cmax`, `%F`, `fu`, `t1/2`) and `0` EuropePMC/CT.gov/OpenFDA hits (`AENGNZMXXWOIGO-UHFFFAOYSA-N`).
- **Target Docking Context**: Docking consensus `-9.915 kcal/mol` (`max_tanimoto = 0.2111`); zero experimental `NLRP3` bioactivity in ChEMBL.
- **Safety Assessment**: No <1 µM off-targets (`>6 µM` M1–M4 only), no cytotoxic/hERG flags, and `0` PAINS/Brenk/NIH alerts.

## 4. Audit Rationale
- **Conclusion**: Preclinical muscarinic-series catalog compound with zero human trials and zero human PK (`Cmax`, `fu`, `%F`, `t1/2`) -> `PK_LOW_EXPOSURE`.