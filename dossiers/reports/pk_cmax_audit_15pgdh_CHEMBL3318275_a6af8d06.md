<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3318275 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL3318275 (`15pgdh_CHEMBL3318275`)

### 1. Clinical & Human PK Coverage
- **ChEMBL Molecule Status:** `max_phase = null`, `oral = false`, `withdrawn_flag = false`, `pref_name = null` (`CHEMBL3318275`).
- **ClinicalTrials.gov v2:** 0 matching clinical trials.
- **OpenFDA Drug Labels:** 0 matching approved/OTC drug labels for `CHEMBL3318275`.
- **Human PK Parameters:** 0 human PK records (Cmax = N/A, fu = N/A, oral %F = N/A, t1/2 = N/A).
- **PubChem PUG-REST:** CID 2814661 (`InChIKey`: `ROJQNRIFDLTPPC-UHFFFAOYSA-N`).

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / MW:** `C17H12F3NO2S` | `MW = 351.35 g/mol`
- **Lipophilicity & Polarity:** `ALogP = 4.66` | `TPSA = 46.17 A^2`
- **H-Bonding & Flexibility:** `HBD = 1` | `HBA = 2` | `RotB = 3`
- **Drug-Likeness:** `Ro5 violations = 0` | `QED = 0.7459`
- **PAINS / Brenk Alerts:** PAINS: None (0) | Brenk: None (0)

### 3. Preclinical Bioactivity, Off-Target & ADMET Evidence
- **ChEMBL Bioactivities:** Three entries in `CHEMBL3352524` (`PMID:25027940`): `45.4%` inhibition of *Pseudomonas aeruginosa* ExoU (`CHEMBL612545`) at 5 uM, and `Activity > 90.0%` assessed as cell viability at 5 uM after 48 h in both HEK-293T (`CHEMBL3706568`) and *Saccharomyces cerevisiae* (`CHEMBL361`), confirming >90% cell survival (non-cytotoxic at 5 uM, consistent with `PMID:25027940` abstract).
- **Exposure & PK Gap:** Zero clinical trials, zero human Cmax/fu/%F data, and no ADMET/hERG characterization.

### 4. Verdict Rationale
- **Assigned Verdict:** `PK_LOW_EXPOSURE` (target `15pgdh`, docking consensus `-10.121 kcal/mol`).