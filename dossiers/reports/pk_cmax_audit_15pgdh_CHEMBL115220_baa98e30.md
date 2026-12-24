<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL115220 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL115220 (`15pgdh_CHEMBL115220`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 449087)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (exact ID / InChIKey / synonyms):** 0 hits for `CHEMBL115220`/InChIKey; 3 hits for `PNU-292137` (PMID:15189033, PMID:15828833, PMID:43121826)
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 291.35 Da | **ALogP:** 3.622 | **TPSA:** 57.78 A^2
- **HBD / HBA / RotB:** 2 / 2 / 4 | **Formal Charge:** 0 | **Ro5 Violations:** 0 | **QED:** 0.771
- **PAINS:** 0 | **Brenk:** 0 | **ChEMBL Structural Alerts:** 0
- **InChIKey:** `RIGZCVNCFXYBEG-UHFFFAOYSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL2094128` / `CHEMBL301` (CDK2/cyclin A, *Homo sapiens*): `IC50 = 37.0 nM` (`pChEMBL = 7.43`); CDK2/cyclin E (`CHEMBL2094126`): `IC50 = 92.0 nM` (`pChEMBL = 7.04`); CDK5 (`CHEMBL1907600`/`CHEMBL4036`): `IC50 = 114.0 nM` (`pChEMBL = 6.94`); CDK1 (`CHEMBL2094127`/`CHEMBL308`): `IC50 = 270.0-279.0 nM` [docs `CHEMBL1148336`, `CHEMBL1143606`, `CHEMBL1240533`]
- Human tumor cell antiproliferation (`CHEMBL1148336`, `CHEMBL1143606`): HCT-116 (`CHEMBL394`) `IC50 = 73.0 nM`; HT-29 (`CHEMBL384`) `IC50 = 170.0 nM`; A2780 (`CHEMBL614004`) `IC50 = 286.0 nM`; DU-145 (`CHEMBL613508`) `IC50 = 651.0 nM`
- Rat preclinical PK (`CHEMBL376`, `CHEMBL1148336`): PO 10 mg/kg `F = 89.8 %`, `T1/2 = 2.38 hr`, `Tmax = 1.39 hr`, `AUC = 11123.74 ng.hr.mL-1`, `Cmax = 9.63 nM`; IV 5 mg/kg `CL = 13.5 mL.min-1.kg-1`, `Vdss = 1.057 L.kg-1`, `T1/2 = 1.0 hr`, `Cmax = 19.4 nM`; HSA PPB = `99.0 %`, pH 7 solubility = `22000.0 nM`
- **Verified Literature:** PMID:15189033 (2004), PMID:15828833 (2005), PMID:16584130 (2006), PMID:30343954 (2018)

### 4. PK / Safety Assessment
CHEMBL115220 (`PNU-292137`, PubChem CID 449087; ChEMBL `max_phase`: null) has 0 ClinicalTrials.gov studies, 0 OpenFDA labels (HTTP 404), and 0 human PK/Cmax/fu/%F data. Although rat preclinical PK shows high oral bioavailability (`F = 89.8 %`, `T1/2 = 2.38 hr`, HSA PPB `99.0 %`) and RDKit gives Ro5=0 (MW 291.35, ALogP 3.622, TPSA 57.78 A^2, QED 0.771, 0 PAINS/Brenk), ChEMBL (66 records across 4 papers) establishes it as a potent cytotoxic CDK2/cyclin A inhibitor (`IC50 = 37.0 nM`) with nanomolar antiproliferative toxicity across human HCT-116 (`73.0 nM`), HT-29 (`170.0 nM`), and A2780 (`286.0 nM`) cells. Potent cell-cycle arrest and cytotoxicity block progression.
