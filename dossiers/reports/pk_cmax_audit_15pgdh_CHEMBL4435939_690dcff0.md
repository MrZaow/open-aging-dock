<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL4435939 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL4435939 (`15pgdh_CHEMBL4435939`)

### 1. Clinical & Human PK Coverage
- **ChEMBL Molecule Status:** `max_phase = null`, `oral = false`, `withdrawn_flag = false`, `pref_name = null` (`CHEMBL4435939`).
- **ClinicalTrials.gov v2:** 0 matching clinical trials.
- **OpenFDA Drug Labels:** 0 matching approved/OTC drug labels for `CHEMBL4435939`.
- **Human PK Parameters:** 0 human PK records (Cmax = N/A, fu = N/A, oral %F = N/A, t1/2 = N/A).
- **PubChem PUG-REST:** CID 57940898 (`InChIKey`: `NFMDPZLVYVBKKO-UHFFFAOYSA-N`).

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / MW:** `C19H14N4O` | `MW = 314.35 g/mol`
- **Lipophilicity & Polarity:** `ALogP = 3.87` | `TPSA = 78.5 A^2`
- **H-Bonding & Flexibility:** `HBD = 1` | `HBA = 4` | `RotB = 4`
- **Drug-Likeness:** `Ro5 violations = 0` | `QED = 0.6198`
- **PAINS / Brenk Alerts:** PAINS: None (0) | Brenk: None (0)

### 3. Preclinical Bioactivity, Off-Target & ADMET Evidence
- **ChEMBL Bioactivities:** Single entry in `CHEMBL4321816` (`PMID:31550153`): `EC150 > 10.0 uM` (`CHEMBL612545`) for anti-dysferlinopathy activity in patient iPSC-derived human dermal myocytes. While `PMID:31550153` identifies tubulin polymerization as the series target for potent analogues, this specific compound showed `EC150 > 10.0 uM` and has no nM off-target data.
- **Exposure & PK Gap:** Contains a 2-furan ring (CYP bioactivation watchpoint) despite PAINS=0/Brenk=0; zero human PK/Cmax/fu/%F or ADMET data exist.

### 4. Verdict Rationale
- **Assigned Verdict:** `PK_LOW_EXPOSURE` (target `15pgdh`, docking consensus `-10.119 kcal/mol`).