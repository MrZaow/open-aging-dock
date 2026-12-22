<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3310767 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL3310767 -> 15-PGDH (`15pgdh_CHEMBL3310767`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Human PK Availability
- **Development Stage (`CHEMBL3310767`)**: Preclinical catalog compound (`source=ChEMBL37`, `phase=Catalog`, ChEMBL `max_phase=None`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` mechanisms, `0` drug indications, `0` drug warnings).
- **ClinicalTrials.gov & OpenFDA**: `0` registered clinical trials (`ct_all=0`) and `0` FDA drug labels (OpenFDA `404` not found); EuropePMC direct queries for `CHEMBL3310767` and InChIKey `YIQPFUPYLOVAHI-UHFFFAOYSA-N` returned `0` hits.
- **Human PK Parameters**: **0 human PK data** — human plasma `Cmax`, unbound fraction (`fu`/PPB), oral bioavailability (`%F`), `t1/2`, and human CSF/BBB concentrations are completely unmeasured.

## 2. RDKit Physicochemical Profile & Structural Alerts
- **RDKit Descriptors (`YIQPFUPYLOVAHI-UHFFFAOYSA-N`)**: `MW = 334.42`, `ALogP = 3.48`, `TPSA (PSA) = 51.97 Å²`, `HBD = 1`, `HBA = 4`, `RotB = 6`, `Ro5 violations = 0`, `QED = 0.7497`, formal charge `0` (Phenoxymethyl-tetrahydrotriazolopyridine pyridylmethylamine).
- **Structural Alerts**: `PAINS = 0`, `Brenk = 0`, `NIH = 0`.

## 3. ChEMBL Bioactivities, PubChem Assays & Safety Check
- **ChEMBL Bioactivities (`3` records, doc `CHEMBL3351812`, `PMID:24961642`)**: Weak positive allosteric modulation of rat **Metabotropic glutamate receptor 5 (`CHEMBL2564`)** in HEK293 cells (`EC50 = 2,570.4 nM` and `2,573.0 nM`, `pChEMBL = 5.59`, `68.0%` maximal glutamate response). Zero `15-PGDH` bioactivity.
- **PubChem (`CID 118706786`)**: `3` ChEMBL-imported records (`AID 1180975` `2.5704–2.573 µM`, `AID 1180976`); no Tox21, hERG, or cytotoxicity flags.
- **Literature & PK Gaps**: `PMID:24961642` (2014) specifically noted that oxidative metabolism and high in vivo clearance remained problematic across this mGlu5 PAM series; zero human PK (`Cmax`, `%F`, `fu`, `t1/2`) or CT.gov/OpenFDA hits (`YIQPFUPYLOVAHI-UHFFFAOYSA-N`).
- **Target Docking Context**: Docking consensus `-10.024 kcal/mol` (`max_tanimoto = 0.2027`); zero experimental `15-PGDH` bioactivity in ChEMBL.
- **Safety Assessment**: No <1 µM off-targets, no cytotoxic/hERG flags, and `0` PAINS/Brenk/NIH alerts.

## 4. Audit Rationale
- **Conclusion**: Preclinical mGlu5 SAR analog (`EC50 2.57 µM`) with zero human trials/PK (`Cmax`, `fu`, `%F`, `t1/2`) and series clearance liabilities (`PMID:24961642`) -> `PK_LOW_EXPOSURE`.