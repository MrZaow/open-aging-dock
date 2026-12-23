<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL115692 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL115692 (`15pgdh_CHEMBL115692`)

### 1. Clinical & Human PK Coverage
- **ChEMBL Molecule Status:** `max_phase = null`, `oral = false`, `withdrawn_flag = false`, `pref_name = null` (`CHEMBL115692`).
- **ClinicalTrials.gov v2:** 0 matching clinical trials.
- **OpenFDA Drug Labels:** 0 matching approved/OTC drug labels for `CHEMBL115692`.
- **Human PK Parameters:** 0 human PK records (Cmax = N/A, fu = N/A, oral %F = N/A, t1/2 = N/A).
- **PubChem PUG-REST:** CID 44344959 (`InChIKey`: `NQSBUTKNMCEXFB-UHFFFAOYSA-N`).

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / MW:** `C20H21NO4` | `MW = 339.39 g/mol`
- **Lipophilicity & Polarity:** `ALogP = 3.16` | `TPSA = 71.7 A^2`
- **H-Bonding & Flexibility:** `HBD = 2` | `HBA = 5` | `RotB = 6`
- **Drug-Likeness:** `Ro5 violations = 0` | `QED = 0.6751`
- **PAINS / Brenk Alerts:** PAINS: None (0) | Brenk: het-C-het_not_in_ring

### 3. Preclinical Bioactivity, Off-Target & ADMET Evidence
- **Structural & Reactivity Alert:** RDKit Brenk screening flags `het-C-het_not_in_ring` due to the acyclic hemiaminal (`-NH-CH(OH)-CH2-O-`) side chain, a hydrolytically unstable N,O-acetal motif prone to spontaneous cleavage into isopropylamine and reactive carbonyl species.
- **ChEMBL Bioactivities:** Five phenotypic rat (`CHEMBL376`) measurements in `CHEMBL1126129` (`PMID:1404232`): systolic blood pressure decrease of `12.0%`, `16.0%`, `18.0%`, and `23.0%` at 75 mg/kg in spontaneously hypertensive rats, and `14.5%` paw edema inhibition at 50 mg/kg. No nM biochemical potency or human PK/Cmax/fu/%F data exist.

### 4. Verdict Rationale
- **Assigned Verdict:** `PK_SAFETY_BLOCK` (target `15pgdh`, docking consensus `-10.168 kcal/mol`).