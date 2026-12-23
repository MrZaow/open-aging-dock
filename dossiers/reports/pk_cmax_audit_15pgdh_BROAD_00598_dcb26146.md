<!-- task_key=pk_cmax_audit:15pgdh_BROAD_00598 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: BAY-8002 -> 15-PGDH (`15pgdh_BROAD_00598`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Exposure Profile
- **Clinical Status**: Strictly preclinical (`max_phase=null` in ChEMBL; `0` trials on ClinicalTrials.gov; OpenFDA `404 Not Found`).
- **PK Parameters (%F, Cmax, fu, BBB)**: **Zero human clinical dose, oral `%F`, plasma `Cmax`, `t1/2`, human `fu`, or quantitative BBB/CSF exposure data** are published in EuropePMC, ChEMBL, or CT.gov. Preclinical oncology studies used `BAY-8002` across `246` cancer cell lines and xenografts (achieving at most tumor stasis in DLBCL/solid-tumor models, `PMID:30115664`) or nano-encapsulated formulations (`PMID:43158253`, `PMID:42021558`). Physicochemical profile (`MW 415.85`, `ALogP 4.12`, `PSA 100.54 A^2`, `HBD 2`, carboxylic acid) disfavors passive BBB penetration (`PSA > 90 A^2`).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL5303435`)**: `max_phase=null`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` Ro5 violations, `QED 0.65`, `0` hERG records.
- **Targets vs. 15-PGDH**: Potent, selective **monocarboxylate transporter 1 (`MCT1`/`SLC16A1`, `CHEMBL4360`) inhibitor** (`[3H]-BAY-8002` displacement `Ki = 5.02 nM`, `IC50 = 11.04 nM`; human `DLD-1` cellular lactate transport `IC50 = 85.0 nM`; `PMID:30115664`, `PMID:33333023`). Zero experimental `15-PGDH` bioactivity (`4` potent ChEMBL records); docking `-9.974 kcal/mol` (`STABLE_BINDER`, `1.739 A` RMSD).
- **Safety / Off-Target Liability**: ChEMBL U2OS Incucyte viability assays show modest growth-rate modulation (`0.55–0.97`). However, systemic `MCT1` blockade at nanomolar levels impairs physiological lactate shuttling in erythrocytes, skeletal muscle, immune T cells, and astrocyte-to-neuron neurogenesis (`PMID:41946358`, `PMID:40612939`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered trials on ClinicalTrials.gov (`0` aging or `15-PGDH` studies).
- **Conclusion**: Complete absence of human PK (`Cmax`/`%F`/`fu`), `PSA 100.54 A^2`, and `5.02 nM` `MCT1` target saturation with unvalidated `15-PGDH` potency place `BAY-8002` in `PK_LOW_EXPOSURE`.