<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3310765 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL3310765 (`15pgdh_CHEMBL3310765`)

### 1. Clinical & Human PK Coverage
- **ChEMBL Molecule Status:** `max_phase = null`, `oral = false`, `withdrawn_flag = false`, `pref_name = null` (`CHEMBL3310765`).
- **ClinicalTrials.gov v2:** 0 matching clinical trials.
- **OpenFDA Drug Labels:** 0 matching approved/OTC drug labels for `CHEMBL3310765`.
- **Human PK Parameters:** 0 human PK records (Cmax = N/A, fu = N/A, oral %F = N/A, t1/2 = N/A).
- **PubChem PUG-REST:** CID 118706784 (`InChIKey`: `XHMRZQHOLDKOFK-UHFFFAOYSA-N`).

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / MW:** `C22H25N3O2` | `MW = 363.46 g/mol`
- **Lipophilicity & Polarity:** `ALogP = 4.1` | `TPSA = 48.31 A^2`
- **H-Bonding & Flexibility:** `HBD = 1` | `HBA = 4` | `RotB = 7`
- **Drug-Likeness:** `Ro5 violations = 0` | `QED = 0.6867`
- **PAINS / Brenk Alerts:** PAINS: None (0) | Brenk: None (0)

### 3. Preclinical Bioactivity, Off-Target & ADMET Evidence
- **Safety & Off-Target Block:** ChEMBL records potent positive allosteric modulation of rat mGlu5 (`CHEMBL2564`) with `EC50 = 288.4 nM` and `290.0 nM` (`pChEMBL = 6.54`; 60.0% relative glutamate efficacy; document `CHEMBL3351812`, `PMID:24961642`). With low `TPSA = 48.31 A^2` and `ALogP = 4.1`, CNS penetration and sub-micromolar mGlu5 PAM excitotoxic/convulsant risk represent an unacceptable off-target block for peripheral 15-PGDH inhibition.
- **PK / Clearance Liability:** `PMID:24961642` explicitly notes for this dihydropyrazolo[1,5-a]pyridin-4(5H)-one series that oxidative metabolism and in vivo clearance remained problematic. No human PK, Cmax, fu, or oral bioavailability (%F) data exist.

### 4. Verdict Rationale
- **Assigned Verdict:** `PK_SAFETY_BLOCK` (target `15pgdh`, docking consensus `-10.183 kcal/mol`).