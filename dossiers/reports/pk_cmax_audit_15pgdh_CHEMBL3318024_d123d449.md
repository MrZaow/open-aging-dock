<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3318024 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL3318024 (`15pgdh_CHEMBL3318024`)

### 1. Clinical & Human PK Coverage
- **ChEMBL Molecule Status:** `max_phase = null`, `oral = false`, `withdrawn_flag = false`, `pref_name = null` (`CHEMBL3318024`).
- **ClinicalTrials.gov v2:** 0 matching clinical trials.
- **OpenFDA Drug Labels:** 0 matching approved/OTC drug labels for `CHEMBL3318024`.
- **Human PK Parameters:** 0 human PK records (Cmax = N/A, fu = N/A, oral %F = N/A, t1/2 = N/A).
- **PubChem PUG-REST:** CID 53239374 (`InChIKey`: `WWUXHXQJFWXACS-UHFFFAOYSA-N`).

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / MW:** `C19H20N4O3` | `MW = 352.39 g/mol`
- **Lipophilicity & Polarity:** `ALogP = 3.46` | `TPSA = 85.37 A^2`
- **H-Bonding & Flexibility:** `HBD = 2` | `HBA = 5` | `RotB = 5`
- **Drug-Likeness:** `Ro5 violations = 0` | `QED = 0.7344`
- **PAINS / Brenk Alerts:** PAINS: None (0) | Brenk: None (0)

### 3. Preclinical Bioactivity, Off-Target & ADMET Evidence
- **Potent Off-Target & Cytotoxicity Block:** Among 22 ChEMBL entries in `CHEMBL3351448` (`PMID:25022204`), the compound potently inhibits Aurora kinase B (`CHEMBL2185`, `IC50 = 624.0 nM`, `pChEMBL = 6.21`) and ERK2 (`CHEMBL4040`, `IC50 = 742.0 nM`, `pChEMBL = 6.13`), driving antiproliferative cytotoxicity in HCT116 (`IC50 = 4360.0 nM`, `pChEMBL = 5.36`) and MDA-MB-468 (`CHEMBL614335`, `IC50 = 21870.0 nM`). Aurora B/ERK2 inhibition carries mitotic/myelosuppressive toxicity risk.
- **Preclinical ADMET Snapshot:** ChEMBL also logs PBS+1% BSA solubility = `5700.0 nM`, `LogD = 2.4`, `CHI = 73.3`, and 1 h mouse liver microsome stability = `45.4%` parent remaining; hERG (`CHEMBL240`), CYP3A4 (`CHEMBL340`), mouse plasma stability, and Caco-2 permeability are marked Not Determined. Zero human PK/Cmax/fu/%F.

### 4. Verdict Rationale
- **Assigned Verdict:** `PK_SAFETY_BLOCK` (target `15pgdh`, docking consensus `-10.14 kcal/mol`).