<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL19456 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL19456 (`15pgdh_CHEMBL19456`)

### 1. Clinical & Human PK Coverage
- **ChEMBL Molecule Status:** `max_phase = null`, `oral = false`, `withdrawn_flag = false`, `pref_name = null` (`CHEMBL19456`).
- **ClinicalTrials.gov v2:** 0 matching clinical trials.
- **OpenFDA Drug Labels:** 0 matching approved/OTC drug labels for `CHEMBL19456`.
- **Human PK Parameters:** 0 human PK records (Cmax = N/A, fu = N/A, oral %F = N/A, t1/2 = N/A).
- **PubChem PUG-REST:** CID 1376952 (`InChIKey`: `UOZOSRILENAGRW-MDZDMXLPSA-N`).

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / MW:** `C18H15N` | `MW = 245.32 g/mol`
- **Lipophilicity & Polarity:** `ALogP = 4.71` | `TPSA = 12.89 A^2`
- **H-Bonding & Flexibility:** `HBD = 0` | `HBA = 1` | `RotB = 2`
- **Drug-Likeness:** `Ro5 violations = 0` | `QED = 0.6366`
- **PAINS / Brenk Alerts:** PAINS: None (0) | Brenk: None (0)

### 3. Preclinical Bioactivity, Off-Target & ADMET Evidence
- **ChEMBL Bioactivities:** Three entries in `CHEMBL1124246` (`PMID:3336013`): choline O-acetyltransferase (`CHEMBL3945`) `IC50 = 40000.0 nM` (`40 uM`, `pChEMBL = 4.40`), acetylcholinesterase (`CHEMBL3199`) `Not active` up to 0.001 M (`1 mM`), and specificity ratio `> 25.0`.
- **Physicochemical & PK Gap:** Very low polarity (`TPSA = 12.89 A^2`, `HBD = 0`, `ALogP = 4.71`) and trans-stilbene-like styrylpyridine photoisomerization potential; zero human clinical trials, zero human Cmax/fu/%F, and no hERG/ADMET measurements.

### 4. Verdict Rationale
- **Assigned Verdict:** `PK_LOW_EXPOSURE` (target `15pgdh`, docking consensus `-10.117 kcal/mol`).