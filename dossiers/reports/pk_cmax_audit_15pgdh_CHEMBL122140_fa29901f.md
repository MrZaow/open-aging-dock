<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL122140 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — `15pgdh_CHEMBL122140` (`CHEMBL122140`)

**Target**: `15pgdh` | **Phase**: `Catalog` | **Verdict**: `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status (Mode 1 Live HTTP)
- **ChEMBL (`CHEMBL122140`)**: `pref_name = None`, `max_phase = None`, `molecule_type = Small molecule`, `black_box_warning = 0`, `withdrawn_flag = False`, `mechanisms = 0`, `indications = 0`, `drug_warnings = 0`.
- **ClinicalTrials.gov v2**: `0` studies (`CHEMBL122140` and InChIKey `QQFAWAZKZLOJGU-UHFFFAOYSA-N`).
- **OpenFDA Drug Labels**: `0` labels.
- **EuropePMC (direct ID/InChIKey)**: `0` hits; **PubChem**: `CID 9883552`.
- **Human PK Parameters**: `0` human PK data (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`).

### 2. Physicochemical & Structural Profile (RDKit)
- **Descriptors**: `MW = 320.39`, `ALogP = 3.115`, `TPSA = 36.69 Å²`, `HBD = 0`, `HBA = 4`, `RotB = 3`, `Ro5 violations = 0`, `QED = 0.6949`.
- **Structural Alerts**: `PAINS=[], BRENK=['cumarine'], NIH=[]`.

### 3. Safety Block Rationale
- **Potent Human Off-Target**: Cloned human D(4) dopamine receptor (`CHEMBL219`, *Homo sapiens*) `Ki = 27.0 nM` (`pChEMBL = 7.57`, `PMID:10479303`), with 196-fold selectivity over D2L (`Ki = 5300.0 nM`, `CHEMBL2095396`).
- **Structural Alert & Exposure**: RDKit flags Brenk `cumarine`; `TPSA = 36.69` and `ALogP = 3.115` indicate CNS-permeant aminergic risk unsuitable for chronic 15-PGDH therapy.

### 4. Verified ChEMBL Bioactivities
3 ChEMBL bioactivity records:
- D(4) dopamine receptor (`CHEMBL219`, Homo sapiens): `Ki = 27.0 nM`, pChEMBL=7.57 [CHEMBL1132384, PMID:10479303, J Med Chem 1999]
- Dopamine receptors; D2 & D4 (`CHEMBL2095396`, Homo sapiens): `Ki = 5300.0 nM`, pChEMBL=5.28 [CHEMBL1132384, PMID:10479303, J Med Chem 1999]
- Dopamine receptors; D2 & D4 (`CHEMBL2095396`, Homo sapiens): `Ratio = 196.0 ` [CHEMBL1132384, PMID:10479303, J Med Chem 1999]
