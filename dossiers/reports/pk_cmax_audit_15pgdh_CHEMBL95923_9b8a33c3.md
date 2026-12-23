<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL95923 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL95923 (`15pgdh_CHEMBL95923`)

### 1. Clinical & Human PK Coverage
- **ChEMBL Molecule Status:** `max_phase = null`, `oral = false`, `withdrawn_flag = false`, `pref_name = null` (`CHEMBL95923`).
- **ClinicalTrials.gov v2:** 0 matching clinical trials.
- **OpenFDA Drug Labels:** 0 matching approved/OTC drug labels for `CHEMBL95923`.
- **Human PK Parameters:** 0 human PK records (Cmax = N/A, fu = N/A, oral %F = N/A, t1/2 = N/A).
- **PubChem PUG-REST:** CID 44328640 (`InChIKey`: `INSPUQMNGZSNFZ-UHFFFAOYSA-N`).

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / MW:** `C21H17NO3` | `MW = 331.37 g/mol`
- **Lipophilicity & Polarity:** `ALogP = 3.03` | `TPSA = 42.68 A^2`
- **H-Bonding & Flexibility:** `HBD = 0` | `HBA = 4` | `RotB = 1`
- **Drug-Likeness:** `Ro5 violations = 0` | `QED = 0.643`
- **PAINS / Brenk Alerts:** PAINS: None (0) | Brenk: triple_bond

### 3. Preclinical Bioactivity, Off-Target & ADMET Evidence
- **Structural Alert:** RDKit Brenk screening flags `triple_bond` from the internal phenylethynyl substituent, a metabolic/reactive liability.
- **ChEMBL Bioactivities:** Two single-concentration 50 uM measurements: `92.0%` basal inhibition of human platelet PDE2 (`CHEMBL2652`, `CHEMBL1148432`, `PMID:15125945`) and `70.0%` inhibition of PDE3A (`CHEMBL241`, `CHEMBL1138146`, `PMID:16290931`). No human PK, Cmax, fu, or %F data exist.

### 4. Verdict Rationale
- **Assigned Verdict:** `PK_SAFETY_BLOCK` (target `15pgdh`, docking consensus `-10.154 kcal/mol`).