<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL121634 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL121634 (`15pgdh_CHEMBL121634`)

### 1. Clinical & Human PK Coverage
- **ChEMBL Molecule Status:** `max_phase = null`, `oral = false`, `withdrawn_flag = false`, `pref_name = null` (`CHEMBL121634`).
- **ClinicalTrials.gov v2:** 0 matching clinical trials.
- **OpenFDA Drug Labels:** 0 matching approved/OTC drug labels for `CHEMBL121634`.
- **Human PK Parameters:** 0 human PK records (Cmax = N/A, fu = N/A, oral %F = N/A, t1/2 = N/A).
- **PubChem PUG-REST:** CID 44347850 (`InChIKey`: `NFKQTZDOLKHBPO-UHFFFAOYSA-N`).

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / MW:** `C18H14O2` | `MW = 262.31 g/mol`
- **Lipophilicity & Polarity:** `ALogP = 4.13` | `TPSA = 37.3 A^2`
- **H-Bonding & Flexibility:** `HBD = 1` | `HBA = 1` | `RotB = 3`
- **Drug-Likeness:** `Ro5 violations = 0` | `QED = 0.7702`
- **PAINS / Brenk Alerts:** PAINS: None (0) | Brenk: None (0)

### 3. Preclinical Bioactivity, Off-Target & ADMET Evidence
- **ChEMBL Bioactivities:** Three entries in `CHEMBL1124955` (`PMID:2104936`): `2.0%` inhibition of rat RBL-1 5-lipoxygenase (`CHEMBL312`), `15.0%` inhibition of bovine seminal vesicle cyclooxygenase (`CHEMBL2096674`), and `0.0%` inhibition in mouse arachidonic acid ear edema (`CHEMBL375`) at 100 ug/ear.
- **Exposure & PK Gap:** No PAINS/Brenk alerts and no potent off-target/cytotoxic signal observed, but zero human clinical trials, zero human Cmax/fu/%F data, and zero experimental ADMET characterization.

### 4. Verdict Rationale
- **Assigned Verdict:** `PK_LOW_EXPOSURE` (target `15pgdh`, docking consensus `-10.139 kcal/mol`).