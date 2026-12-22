<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL14698 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL14698 -> 15-PGDH (`15pgdh_CHEMBL14698`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Human PK Availability
- **Development Stage (`CHEMBL14698`)**: Preclinical catalog compound (`source=ChEMBL37`, `phase=Catalog`, ChEMBL `max_phase=None`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` mechanisms, `0` drug indications, `0` drug warnings).
- **ClinicalTrials.gov & OpenFDA**: `0` registered clinical trials (`ct_all=0`) and `0` FDA drug labels (OpenFDA `404` not found); EuropePMC direct queries for `CHEMBL14698` and InChIKey `VENKRQMGDZPEIV-UHFFFAOYSA-N` returned `0` hits.
- **Human PK Parameters**: **0 human PK data** — human plasma `Cmax`, unbound fraction (`fu`/PPB), oral bioavailability (`%F`), `t1/2`, and human CSF/BBB concentrations are completely unmeasured.

## 2. RDKit Physicochemical Profile & Structural Alerts
- **RDKit Descriptors (`VENKRQMGDZPEIV-UHFFFAOYSA-N`)**: `MW = 324.40`, `ALogP = 4.61`, `TPSA (PSA) = 50.44 Å²`, `HBD = 1`, `HBA = 4`, `RotB = 4`, `Ro5 violations = 0`, `QED = 0.7119`, formal charge `0` (Ortho-tolyl 4-hydroxypyrone).
- **Structural Alerts**: `PAINS = 0`, `Brenk = 0`, `NIH = 0`.

## 3. ChEMBL Bioactivities, PubChem Assays & Safety Check
- **ChEMBL Bioactivities (`1` record, doc `CHEMBL1149949`)**: Weak inhibitory activity against **HIV-1 protease (`CHEMBL243`)** with `IC50 = 14,160.0 nM` (`14.16 µM`, `pChEMBL = 4.85`). Zero experimental `15-PGDH` bioactivity.
- **PubChem (`CID 54681279`)**: `2` ChEMBL-imported HIV protease records (`AID 162183` at `14.16 µM`, `AID 1963988`); no Tox21, hERG, or cytotoxicity flags.
- **Literature & Preclinical Gaps**: `CHEMBL1149949` (*Bioorg Med Chem Lett*, 1996) lacks a PubMed PMID in ChEMBL/EuropePMC (`hitCount=0` for `CHEMBL14698` and InChIKey `VENKRQMGDZPEIV-UHFFFAOYSA-N`); zero animal or human PK reported.
- **Target Docking Context**: Docking consensus `-10.171 kcal/mol` (`max_tanimoto = 0.1944`); zero experimental `15-PGDH` bioactivity in ChEMBL.
- **Safety Assessment**: No cytotoxic, hERG, PAINS (`0`), Brenk (`0`), or NIH (`0`) alerts identified.

## 4. Audit Rationale
- **Conclusion**: Preclinical catalog molecule with zero human trials/PK (`Cmax`, `fu`, `%F`, `t1/2`) and only weak `14.16 µM` HIV-1 PR binding dictates `PK_LOW_EXPOSURE`.