<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL28364 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL28364 -> 15-PGDH (`15pgdh_CHEMBL28364`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Human PK Availability
- **Development Stage (`CHEMBL28364`)**: Preclinical catalog compound (`source=ChEMBL37`, `phase=Catalog`, ChEMBL `max_phase=None`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` mechanisms, `0` drug indications, `0` drug warnings).
- **ClinicalTrials.gov & OpenFDA**: `0` registered clinical trials (`ct_all=0`) and `0` FDA drug labels (OpenFDA `404` not found); EuropePMC direct queries for `CHEMBL28364` and InChIKey `ZOCLJCAVNUJTFZ-UHFFFAOYSA-N` returned `0` hits.
- **Human PK Parameters**: **0 human PK data** — human plasma `Cmax`, unbound fraction (`fu`/PPB), oral bioavailability (`%F`), `t1/2`, and human CSF/BBB concentrations are completely unmeasured.

## 2. RDKit Physicochemical Profile & Structural Alerts
- **RDKit Descriptors (`ZOCLJCAVNUJTFZ-UHFFFAOYSA-N`)**: `MW = 303.36`, `ALogP = 4.66`, `TPSA (PSA) = 49.33 Å²`, `HBD = 2`, `HBA = 2`, `RotB = 5`, `Ro5 violations = 0`, `QED = 0.7202`, formal charge `0` (Biphenylmethylaminobenzoic acid (cetaben analog)).
- **Structural Alerts**: `PAINS = 0`, `Brenk = 0`, `NIH = 0`.

## 3. ChEMBL Bioactivities, PubChem Assays & Safety Check
- **ChEMBL Bioactivities (`7` records, doc `CHEMBL1122501`, `PMID:6604816`)**: Evaluated in **Rattus norvegicus (`CHEMBL376`)** in vivo diet studies (sterol lowering `90%–98%` and triglyceride lowering `42%–70%` at `0.025%–0.10%` of diet) and weak in vitro **Sterol O-acyltransferase 1 (`CHEMBL285`, ACAT)** inhibition (`7.0%`). Zero `15-PGDH` bioactivity.
- **PubChem (`CID 13079670`, CAS `61439-49-4`)**: `7` ChEMBL-derived records (`AID 31507`, `175056`, `175069`, `175072`, `175097`, `175247`, `175249`); no hERG or cytotoxicity alerts.
- **Literature & PK Gaps**: `PMID:6604816` (1983) advanced cetaben sodium (`150`), not `CHEMBL28364`, and provides zero human or quantitative plasma `Cmax`, `%F`, `fu`, or `t1/2` data; EuropePMC/CT.gov/OpenFDA returned `0` hits for `CHEMBL28364`, InChIKey `ZOCLJCAVNUJTFZ-UHFFFAOYSA-N`, and `61439-49-4`.
- **Target Docking Context**: Docking consensus `-10.168 kcal/mol` (`max_tanimoto = 0.2542`); zero experimental `15-PGDH` bioactivity in ChEMBL.
- **Safety Assessment**: No cytotoxic, hERG, PAINS (`0`), Brenk (`0`), or NIH (`0`) alerts; free carboxylic acid (`TPSA 49.33 Å²`).

## 4. Audit Rationale
- **Conclusion**: Legacy preclinical hypolipidemic analog with zero human trials/PK (`Cmax`, `fu`, `%F`, `t1/2`) and zero human exposure data -> `PK_LOW_EXPOSURE`.