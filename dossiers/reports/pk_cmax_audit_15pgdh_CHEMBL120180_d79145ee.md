<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL120180 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — `15pgdh_CHEMBL120180` (`CHEMBL120180`)

**Target**: `15pgdh` | **Phase**: `Catalog` | **Verdict**: `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status (Mode 1 Live HTTP)
- **ChEMBL (`CHEMBL120180`)**: `pref_name = None`, `max_phase = None`, `molecule_type = Small molecule`, `black_box_warning = 0`, `withdrawn_flag = False`, `mechanisms = 0`, `indications = 0`, `drug_warnings = 0`.
- **ClinicalTrials.gov v2**: `0` studies (`CHEMBL120180` and InChIKey `AGUSVDYRTJEUHT-MRXNPFEDSA-N`).
- **OpenFDA Drug Labels**: `0` labels.
- **EuropePMC (direct ID/InChIKey)**: `0` hits; **PubChem**: `CID 14925498`.
- **Human PK Parameters**: `0` human PK data (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`).

### 2. Physicochemical & Structural Profile (RDKit)
- **Descriptors**: `MW = 328.48`, `ALogP = 3.612`, `TPSA = 41.13 Å²`, `HBD = 2`, `HBA = 3`, `RotB = 3`, `Ro5 violations = 0`, `QED = 0.9035`.
- **Structural Alerts**: `PAINS=[], BRENK=[], NIH=[]`.

### 3. Safety Block Rationale
- **Potent Off-Target (via ChEMBL hierarchy)**: While `CHEMBL120180` directly lists 0 activity rows, PubChem synonym mapping and ChEMBL `molecule_hierarchy` confirm `CHEMBL1203171` has `active_chembl_id = CHEMBL120180` and `parent_chembl_id = CHEMBL120180`. `CHEMBL1203171` exhibits `IC50 = 20.2 nM` (`pChEMBL = 7.70`) at rat hippocampal 5-hydroxytryptamine receptor 1A (`CHEMBL273`, `[3H]-8-OH-DPAT` displacement, `PMID:7902439`).
- **PK/CNS Implication**: `MW = 328.48`, `ALogP = 3.612`, `TPSA = 41.13`, `0` Ro5 violations, and `QED = 0.9035` indicate high passive permeability and CNS exposure, creating serotonergic motor/thermoregulatory liabilities.

### 4. Verified ChEMBL Bioactivities
2 ChEMBL bioactivity records (retrieved via ChEMBL hierarchy child `CHEMBL1203171`, `active_chembl_id=CHEMBL120180`):
- 5-hydroxytryptamine receptor 1A (`CHEMBL273`, Rattus norvegicus): `Inhibition = 0.0000955 %` [CHEMBL1126894, PMID:7902439, J Med Chem 1993]
- 5-hydroxytryptamine receptor 1A (`CHEMBL273`, Rattus norvegicus): `IC50 = 20.2 nM`, pChEMBL=7.70 [CHEMBL1126894, PMID:7902439, J Med Chem 1993]
