<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL120903 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — `15pgdh_CHEMBL120903` (`CHEMBL120903`)

**Target**: `15pgdh` | **Phase**: `Catalog` | **Verdict**: `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status (Mode 1 Live HTTP)
- **ChEMBL (`CHEMBL120903`)**: `pref_name = None`, `max_phase = None`, `molecule_type = Small molecule`, `black_box_warning = 0`, `withdrawn_flag = False`, `mechanisms = 0`, `indications = 0`, `drug_warnings = 0`.
- **ClinicalTrials.gov v2**: `0` studies (`CHEMBL120903` and InChIKey `OZMFVKDFRHXPOM-UHFFFAOYSA-N`).
- **OpenFDA Drug Labels**: `0` labels.
- **EuropePMC (direct ID/InChIKey)**: `0` hits; **PubChem**: `CID 10069784`.
- **Human PK Parameters**: `0` human PK data (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`).

### 2. Physicochemical & Structural Profile (RDKit)
- **Descriptors**: `MW = 404.49`, `ALogP = 4.647`, `TPSA = 53.17 Å²`, `HBD = 1`, `HBA = 3`, `RotB = 4`, `Ro5 violations = 0`, `QED = 0.6444`.
- **Structural Alerts**: `PAINS=[], BRENK=[], NIH=[]`.

### 3. Safety Block Rationale
- **Severe Multi-Aminergic Off-Targets**: Sub-nanomolar antagonism at rat 5-HT2A (`CHEMBL322`: `Kd = 0.631 nM`, `pChEMBL = 9.20`; `Ki = 9.12 nM`, `pChEMBL = 8.04`, `PMID:11754579`, `PMID:9934473`), potent activity at rat 5-HT2B (`CHEMBL323`: `Kd = 60.26 nM`, `pChEMBL = 7.22`, `PMID:11754579` — cardiac valvulopathy risk target), human 5-HT2C (`CHEMBL225`: `Ki = 588.84 nM`, `pChEMBL = 6.23`), and rat D2 (`CHEMBL339`: `Ki = 562.34 nM`, `pChEMBL = 6.25`).
- **Clinical Block**: Chronic exposure for 15-PGDH is precluded by sub-nanomolar serotonergic/aminergic receptor engagement.

### 4. Verified ChEMBL Bioactivities
10 ChEMBL bioactivity records:
- 5-hydroxytryptamine receptor 2A (`CHEMBL322`, Rattus norvegicus): `Ki = 9.12 nM`, pChEMBL=8.04 [CHEMBL1135402, PMID:11754579, J Med Chem 2002]
- 5-hydroxytryptamine receptor 2A (`CHEMBL322`, Rattus norvegicus): `Kd = 0.631 nM`, pChEMBL=9.20 [CHEMBL1135402, PMID:11754579, J Med Chem 2002]
- 5-hydroxytryptamine receptor 2B (`CHEMBL323`, Rattus norvegicus): `Kd = 60.26 nM`, pChEMBL=7.22 [CHEMBL1135402, PMID:11754579, J Med Chem 2002]
- 5-hydroxytryptamine receptor 2C (`CHEMBL225`, Homo sapiens): `Ki = 588.84 nM`, pChEMBL=6.23 [CHEMBL1135402, PMID:11754579, J Med Chem 2002]
- Serotonin receptor 2a and 2b (5HT2A and 5HT2B) (`CHEMBL2111398`, Rattus norvegicus): `Ratio = 96.0 ` [CHEMBL1135402, PMID:11754579, J Med Chem 2002]
- Serotonin receptor 2a and 2c (5HT2A and 5HT2C) (`CHEMBL2111383`, Rattus norvegicus): `Ratio = 65.0 ` [CHEMBL1135402, PMID:11754579, J Med Chem 2002]
- D(2) dopamine receptor (`CHEMBL339`, Rattus norvegicus): `Ki = 562.34 nM`, pChEMBL=6.25 [CHEMBL1131355, PMID:9934473, Bioorg Med Chem Lett 1998]
- 5-hydroxytryptamine receptor 2A (`CHEMBL322`, Rattus norvegicus): `Ki = 9.12 nM`, pChEMBL=8.04 [CHEMBL1131355, PMID:9934473, Bioorg Med Chem Lett 1998]
- Dopamine D2 receptor and serotonin 2a receptor (`CHEMBL2111468`, Homo sapiens): `Ratio = 1.29 ` [CHEMBL1131355, PMID:9934473, Bioorg Med Chem Lett 1998]
- 5-hydroxytryptamine receptor 2A (`CHEMBL322`, Rattus norvegicus): `Kd = 0.631 nM`, pChEMBL=9.20 [CHEMBL1131355, PMID:9934473, Bioorg Med Chem Lett 1998]
