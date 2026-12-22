<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL18864 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL18864 -> 15-PGDH (`15pgdh_CHEMBL18864`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Human PK Availability
- **Development Stage (`CHEMBL18864`)**: Preclinical catalog compound (`source=ChEMBL37`, `phase=Catalog`, ChEMBL `max_phase=None`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` mechanisms, `0` drug indications, `0` drug warnings).
- **ClinicalTrials.gov & OpenFDA**: `0` registered clinical trials (`ct_all=0`) and `0` FDA drug labels (OpenFDA `404` not found); EuropePMC direct queries for `CHEMBL18864` and InChIKey `ASTFJODCVHJWJI-UHFFFAOYSA-N` returned `0` hits.
- **Human PK Parameters**: **0 human PK data** — human plasma `Cmax`, unbound fraction (`fu`/PPB), oral bioavailability (`%F`), `t1/2`, and human CSF/BBB concentrations are completely unmeasured.

## 2. RDKit Physicochemical Profile & Structural Alerts
- **RDKit Descriptors (`ASTFJODCVHJWJI-UHFFFAOYSA-N`)**: `MW = 303.32`, `ALogP = 2.99`, `TPSA (PSA) = 76.58 Å²`, `HBD = 1`, `HBA = 5`, `RotB = 4`, `Ro5 violations = 0`, `QED = 0.6269`, formal charge `0` (2-(Quinolinylmethoxy)phenyl tetrazole).
- **Structural Alerts**: `PAINS = 0`, `Brenk = 0`, `NIH = 0`.

## 3. ChEMBL Bioactivities, PubChem Assays & Safety Check
- **ChEMBL Bioactivities (`7` records, docs `CHEMBL1124743` `PMID:2157009`, `CHEMBL1124940` `PMID:2104935`)**: Sub-micromolar **Cysteinyl leukotriene receptor 1 (`CHEMBL5645`)** binding (`[3H]LTD4` guinea pig lung `Ki = 115.0 nM`, `pChEMBL = 6.94`) and human/guinea-pig **CysLT (`CHEMBL2094254`)** functional strip `IC50 = 200.0 nM` (`pChEMBL = 6.70`), but weak oral in vivo potency in **Cavia porcellus (`CHEMBL369`)** (anaphylaxis `ED50 = 145.0 mg/kg`; LTD4 bronchoconstriction `13%` at `3 mg/kg` i.g., `<89%` at `25 mg/kg` i.g., `90%` at `25 mg/kg` i.d.). Zero `15-PGDH` bioactivity.
- **PubChem (`CID 9948371`)**: `8` ChEMBL-imported records (`AID 55066` `0.115 µM`, `AID 77996` `0.2 µM`, plus guinea-pig in vivo assays); no cytotoxicity or hERG screens.
- **Literature & PK Gaps**: `PMID:2157009` and `PMID:2104935` (1990) selected `RG 7152` / `Wy-49,451` rather than `CHEMBL18864`; zero human PK (`Cmax`, `%F`, `fu`, `t1/2`) and weak `145 mg/kg` oral guinea-pig `ED50`.
- **Target Docking Context**: Docking consensus `-10.027 kcal/mol` (`max_tanimoto = 0.2029`); zero experimental `15-PGDH` bioactivity in ChEMBL.
- **Safety Assessment**: No cytotoxic, hERG, PAINS (`0`), Brenk (`0`), or NIH (`0`) alerts; `115 nM` CysLT1 antagonism is non-toxic/anti-asthmatic (counter-screen selectivity recommended).

## 4. Audit Rationale
- **Conclusion**: Preclinical catalog molecule with zero human trials/PK (`Cmax`, `fu`, `%F`, `t1/2`) and weak oral in vivo efficacy (`ED50 145 mg/kg`) -> `PK_LOW_EXPOSURE`.