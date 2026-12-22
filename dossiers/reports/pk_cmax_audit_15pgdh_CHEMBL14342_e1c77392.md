<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL14342 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL14342 -> 15-PGDH (`15pgdh_CHEMBL14342`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Human PK Availability
- **Development Stage (`CHEMBL14342`)**: Preclinical catalog compound (`source=ChEMBL37`, `phase=Catalog`, ChEMBL `max_phase=None`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` mechanisms, `0` drug indications, `0` drug warnings).
- **ClinicalTrials.gov & OpenFDA**: `0` registered clinical trials (`ct_all=0`) and `0` FDA drug labels (OpenFDA `404` not found); EuropePMC direct queries for `CHEMBL14342` and InChIKey `GGCDFMJEDCGRMB-UHFFFAOYSA-N` returned `0` hits.
- **Human PK Parameters**: **0 human PK data** — human plasma `Cmax`, unbound fraction (`fu`/PPB), oral bioavailability (`%F`), `t1/2`, and human CSF/BBB concentrations are completely unmeasured.

## 2. RDKit Physicochemical Profile & Structural Alerts
- **RDKit Descriptors (`GGCDFMJEDCGRMB-UHFFFAOYSA-N`)**: `MW = 368.41`, `ALogP = 4.08`, `TPSA (PSA) = 68.90 Å²`, `HBD = 1`, `HBA = 6`, `RotB = 4`, `Ro5 violations = 0`, `QED = 0.7002`, formal charge `0` (Benzodioxan 4-hydroxypyrone).
- **Structural Alerts**: `PAINS = 0`, `Brenk = 0`, `NIH = 0`.

## 3. ChEMBL Bioactivities, PubChem Assays & Safety Check
- **ChEMBL Bioactivities (`1` record, doc `CHEMBL1149949`)**: Weak inhibitory activity against **Human immunodeficiency virus type 1 protease (`CHEMBL243`)** with `IC50 = 3,420.0 nM` (`3.42 µM`, `pChEMBL = 5.47`). Zero experimental `15-PGDH` bioactivity.
- **PubChem (`CID 462865`)**: `0` BioAssay summary records (`status=404`); no Tox21, hERG, or cytotoxicity alerts.
- **Literature & Preclinical Gaps**: `CHEMBL1149949` (*Bioorg Med Chem Lett*, 1996) has no indexed PubMed PMID in ChEMBL/EuropePMC (`hitCount=0` for `CHEMBL14342` and InChIKey `GGCDFMJEDCGRMB-UHFFFAOYSA-N`); zero animal or human PK parameters exist.
- **Target Docking Context**: Docking consensus `-10.306 kcal/mol` (`max_tanimoto = 0.2568`); zero experimental `15-PGDH` bioactivity in ChEMBL.
- **Safety Assessment**: No cytotoxic, hERG, PAINS (`0`), Brenk (`0`), or NIH (`0`) structural alerts identified.

## 4. Audit Rationale
- **Conclusion**: Uncharacterized preclinical catalog molecule with zero human PK (`Cmax`, `fu`, `%F`, `t1/2`), zero ClinicalTrials.gov/OpenFDA records, and weak micromolar HIV-1 PR activity (`3.42 µM`) mandates `PK_LOW_EXPOSURE`.