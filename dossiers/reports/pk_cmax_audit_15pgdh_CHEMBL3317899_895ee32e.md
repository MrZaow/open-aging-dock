<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3317899 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL3317899 (`15pgdh_CHEMBL3317899`)

### 1. Clinical & Human PK Coverage
- **ChEMBL Molecule Status:** `max_phase = null`, `oral = false`, `withdrawn_flag = false`, `pref_name = null` (`CHEMBL3317899`).
- **ClinicalTrials.gov v2:** 0 matching clinical trials.
- **OpenFDA Drug Labels:** 0 matching approved/OTC drug labels for `CHEMBL3317899`.
- **Human PK Parameters:** 0 human PK records (Cmax = N/A, fu = N/A, oral %F = N/A, t1/2 = N/A).
- **PubChem PUG-REST:** CID 118708492 (`InChIKey`: `VIQDSQOMTOWQHC-UHFFFAOYSA-N`).

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / MW:** `C20H20N4O3S` | `MW = 396.47 g/mol`
- **Lipophilicity & Polarity:** `ALogP = 1.88` | `TPSA = 86.37 A^2`
- **H-Bonding & Flexibility:** `HBD = 1` | `HBA = 5` | `RotB = 3`
- **Drug-Likeness:** `Ro5 violations = 0` | `QED = 0.7324`
- **PAINS / Brenk Alerts:** PAINS: None (0) | Brenk: None (0)

### 3. Preclinical Bioactivity, Off-Target & ADMET Evidence
- **Potent Off-Target Block:** ChEMBL records potent inhibition of human Poly [ADP-ribose] polymerase 1 (`CHEMBL3105`) with `IC50 = 123.6 nM` (`pChEMBL = 6.91`) and `72.39%` inhibition at 1 umol (`CHEMBL3351610`, `PMID:25086680`). Sub-micromolar PARP1 inhibition introduces severe DNA-damage repair, genotoxicity, and hematologic cytopenia liabilities incompatible with chronic geroprotective 15-PGDH dosing.
- **PK / Exposure Gap:** Zero clinical trials, zero human Cmax/fu/%F data, and no experimental ADMET profiling.

### 4. Verdict Rationale
- **Assigned Verdict:** `PK_SAFETY_BLOCK` (target `15pgdh`, docking consensus `-10.143 kcal/mol`).