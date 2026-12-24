<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL12105 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — `15pgdh_CHEMBL12105` (`CHEMBL12105`)

**Target**: `15pgdh` | **Phase**: `Catalog` | **Verdict**: `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status (Mode 1 Live HTTP)
- **ChEMBL (`CHEMBL12105`)**: `pref_name = None`, `max_phase = None`, `molecule_type = Small molecule`, `black_box_warning = 0`, `withdrawn_flag = False`, `mechanisms = 0`, `indications = 0`, `drug_warnings = 0`.
- **ClinicalTrials.gov v2**: `0` studies (`CHEMBL12105` and InChIKey `XDBNABKBCWWGAR-VAWYXSNFSA-N`).
- **OpenFDA Drug Labels**: `0` labels.
- **EuropePMC (direct ID/InChIKey)**: `0` hits; **PubChem**: `CID 10474368`.
- **Human PK Parameters**: `0` human PK data (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`).

### 2. Physicochemical & Structural Profile (RDKit)
- **Descriptors**: `MW = 371.41`, `ALogP = 2.537`, `TPSA = 80.75 Å²`, `HBD = 0`, `HBA = 5`, `RotB = 6`, `Ro5 violations = 0`, `QED = 0.7291`.
- **Structural Alerts**: `PAINS=[], BRENK=['phthalimide'], NIH=['sulfonyl_heteroatom']`.

### 3. Safety Block Rationale
- **Reactive Electrophile Alerts**: RDKit flags NIH `sulfonyl_heteroatom` and Brenk `phthalimide` corresponding to the reactive N-O-vinylsulfonate succinimide suicide-substrate warhead.
- **Covalent Off-Target Inactivation**: Irreversibly inactivates human Neutrophil elastase (`CHEMBL248`, *Homo sapiens*) with `K obs / 1 = 9428.0 M-1 s-1` (`PMID:2738894`) and `9400.0 M-1 s-1` (`PMID:2319555`), plus `<35.0%` inhibition of Myeloblastin/PR-3 (`CHEMBL3900`). Reactive N-O sulfonate esters pose non-selective covalent binding and poor systemic PK stability.

### 4. Verified ChEMBL Bioactivities
3 ChEMBL bioactivity records:
- Myeloblastin (`CHEMBL3900`, Homo sapiens): `Inhibition < 35.0 %` [CHEMBL1125156, PMID:2319555, J Med Chem 1990]
- Neutrophil elastase (`CHEMBL248`, Homo sapiens): `K obs / 1 = 9400.0 M-1 s-1` [CHEMBL1125156, PMID:2319555, J Med Chem 1990]
- Neutrophil elastase (`CHEMBL248`, Homo sapiens): `K obs / 1 = 9428.0 M-1 s-1` [CHEMBL1124533, PMID:2738894, J Med Chem 1989]
