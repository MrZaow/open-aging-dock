<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL117779 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL117779 (`15pgdh_CHEMBL117779`)

### 1. Clinical & Human PK Coverage
- **ChEMBL Molecule Status:** `max_phase = null`, `oral = false`, `withdrawn_flag = false`, `pref_name = null` (`CHEMBL117779`).
- **ClinicalTrials.gov v2:** 0 matching clinical trials.
- **OpenFDA Drug Labels:** 0 matching approved/OTC drug labels for `CHEMBL117779`.
- **Human PK Parameters:** 0 human PK records (Cmax = N/A, fu = N/A, oral %F = N/A, t1/2 = N/A).
- **PubChem PUG-REST:** CID 44344124 (`InChIKey`: `QOWSFOQUFOYRRT-UHFFFAOYSA-N`).

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / MW:** `C17H15N3O2S` | `MW = 325.39 g/mol`
- **Lipophilicity & Polarity:** `ALogP = 4.23` | `TPSA = 63.25 A^2`
- **H-Bonding & Flexibility:** `HBD = 2` | `HBA = 4` | `RotB = 4`
- **Drug-Likeness:** `Ro5 violations = 0` | `QED = 0.7055`
- **PAINS / Brenk Alerts:** PAINS: None (0) | Brenk: Oxygen-nitrogen_single_bond

### 3. Preclinical Bioactivity, Off-Target & ADMET Evidence
- **Structural & Reactivity Alert:** RDKit Brenk screening flags `Oxygen-nitrogen_single_bond` from the N-phenoxyurea (`-NH-C(=O)-NH-O-Ph`) moiety, a labile N-O bond associated with metabolic cleavage and reactive/mutagenic hydroxylamine-like intermediates.
- **ChEMBL Bioactivities:** Two kinase entries in `CHEMBL1136288` (`PMID:14505655`): `CHEMBL1907600` (CDK5/p35) `IC50 = 16000.0 nM` (`pChEMBL = 4.80`) and `CHEMBL2094128` (CDK2/cyclin A) `IC50 > 100000.0 nM`. Zero human PK/Cmax/fu/%F data.

### 4. Verdict Rationale
- **Assigned Verdict:** `PK_SAFETY_BLOCK` (target `15pgdh`, docking consensus `-10.137 kcal/mol`).