<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL122538 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — `15pgdh_CHEMBL122538` (`CHEMBL122538`)

**Target**: `15pgdh` | **Phase**: `Catalog` | **Verdict**: `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status (Mode 1 Live HTTP)
- **ChEMBL (`CHEMBL122538`)**: `pref_name = None`, `max_phase = None`, `molecule_type = Small molecule`, `black_box_warning = 0`, `withdrawn_flag = False`, `mechanisms = 0`, `indications = 0`, `drug_warnings = 0`.
- **ClinicalTrials.gov v2**: `0` studies (`CHEMBL122538` and InChIKey `PUCXFSMSFDBYFD-UHFFFAOYSA-N`).
- **OpenFDA Drug Labels**: `0` labels.
- **EuropePMC (direct ID/InChIKey)**: `0` hits; **PubChem**: `CID 10382446`.
- **Human PK Parameters**: `0` human PK data (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`).

### 2. Physicochemical & Structural Profile (RDKit)
- **Descriptors**: `MW = 337.44`, `ALogP = 4.483`, `TPSA = 20.31 Å²`, `HBD = 0`, `HBA = 2`, `RotB = 3`, `Ro5 violations = 0`, `QED = 0.8227`.
- **Structural Alerts**: `PAINS=[], BRENK=[], NIH=[]`.

### 3. Safety Block Rationale
- **Potent Multi-Receptor CNS Off-Targets**: Sigma non-opioid intracellular receptor 1 (`CHEMBL287`) `Ki = 9.0 nM` (`pChEMBL = 8.05`), D(2) dopamine receptor (`CHEMBL217`) `Ki = 62.0 nM` (`pChEMBL = 7.21`), and 5-HT2 receptor (`CHEMBL2095200`) `Ki = 101.0 nM` (`pChEMBL = 7.00`), plus oral mouse mescaline-antagonism `ED50 > 10.0 mg/kg` p.o. (`PMID:7905926`).
- **Clinical Block**: Butyrophenone/piperidinyltetralin antipsychotic pharmacology (`TPSA = 20.31`, `ALogP = 4.483`) carries high extrapyramidal and geriatric mortality risk.

### 4. Verified ChEMBL Bioactivities
4 ChEMBL bioactivity records:
- Sigma non-opioid intracellular receptor 1 (`CHEMBL287`, Homo sapiens): `Ki = 9.0 nM`, pChEMBL=8.05 [CHEMBL1127316, PMID:7905926, J Med Chem 1994]
- D(2) dopamine receptor (`CHEMBL217`, Homo sapiens): `Ki = 62.0 nM`, pChEMBL=7.21 [CHEMBL1127316, PMID:7905926, J Med Chem 1994]
- Serotonin 2 (5-HT2) receptor (`CHEMBL2095200`, Homo sapiens): `Ki = 101.0 nM`, pChEMBL=7.00 [CHEMBL1127316, PMID:7905926, J Med Chem 1994]
- Mus musculus (`CHEMBL375`, Mus musculus): `ED50 > 10.0 mg.kg-1` [CHEMBL1127316, PMID:7905926, J Med Chem 1994]
