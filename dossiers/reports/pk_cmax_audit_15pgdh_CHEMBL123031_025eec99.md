<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL123031 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — `15pgdh_CHEMBL123031` (`CHEMBL123031`)

**Target**: `15pgdh` | **Phase**: `Catalog` | **Verdict**: `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status (Mode 1 Live HTTP)
- **ChEMBL (`CHEMBL123031`)**: `pref_name = None`, `max_phase = None`, `molecule_type = Small molecule`, `black_box_warning = 0`, `withdrawn_flag = False`, `mechanisms = 0`, `indications = 0`, `drug_warnings = 0`.
- **ClinicalTrials.gov v2**: `0` studies (`CHEMBL123031` and InChIKey `RBQPTMARORFSKO-UHFFFAOYSA-N`).
- **OpenFDA Drug Labels**: `0` labels.
- **EuropePMC (direct ID/InChIKey)**: `0` hits; **PubChem**: `CID 9907332`.
- **Human PK Parameters**: `0` human PK data (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`).

### 2. Physicochemical & Structural Profile (RDKit)
- **Descriptors**: `MW = 368.86`, `ALogP = 4.077`, `TPSA = 36.69 Å²`, `HBD = 0`, `HBA = 4`, `RotB = 3`, `Ro5 violations = 0`, `QED = 0.6527`.
- **Structural Alerts**: `PAINS=[], BRENK=['cumarine'], NIH=[]`.

### 3. Safety Block Rationale
- **Potent Human Off-Target**: Cloned human D(4) dopamine receptor (`CHEMBL219`, *Homo sapiens*) `Ki = 6.9 nM` (`pChEMBL = 8.16`) and functional `[3H]thymidine` uptake `IC50 = 5.4 nM` (`pChEMBL = 8.27`, `Intrinsic activity = 0.0%`), with 852-fold selectivity over D2L (`Ki = 5882.0 nM`), plus rat i.p. dopamine synthesis modulation at `10 mg/kg` (`19.0%` striatal, `27.0%` hippocampal control, `PMID:10479303`).
- **Structural Alert & Exposure**: RDKit flags Brenk `cumarine`; `TPSA = 36.69` and `ALogP = 4.077` favor CNS penetration.

### 4. Verified ChEMBL Bioactivities
7 ChEMBL bioactivity records:
- D(4) dopamine receptor (`CHEMBL219`, Homo sapiens): `Ki = 6.9 nM`, pChEMBL=8.16 [CHEMBL1132384, PMID:10479303, J Med Chem 1999]
- Dopamine receptors; D2 & D4 (`CHEMBL2095396`, Homo sapiens): `Ki = 5882.0 nM`, pChEMBL=5.23 [CHEMBL1132384, PMID:10479303, J Med Chem 1999]
- D(4) dopamine receptor (`CHEMBL219`, Homo sapiens): `Intrinsic activity = 0.0 %` [CHEMBL1132384, PMID:10479303, J Med Chem 1999]
- D(4) dopamine receptor (`CHEMBL219`, Homo sapiens): `IC50 = 5.4 nM`, pChEMBL=8.27 [CHEMBL1132384, PMID:10479303, J Med Chem 1999]
- Rattus norvegicus (`CHEMBL376`, Rattus norvegicus): `Control = 19.0 %` [CHEMBL1132384, PMID:10479303, J Med Chem 1999]
- Rattus norvegicus (`CHEMBL376`, Rattus norvegicus): `Control = 27.0 %` [CHEMBL1132384, PMID:10479303, J Med Chem 1999]
- D(4) dopamine receptor (`CHEMBL219`, Homo sapiens): `Ratio = 852.0 ` [CHEMBL1132384, PMID:10479303, J Med Chem 1999]
