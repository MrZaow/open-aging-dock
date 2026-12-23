<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL105112 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL105112 (`15pgdh_CHEMBL105112`)

### 1. Clinical & Human PK Coverage
- **ChEMBL Molecule Status:** `max_phase = null`, `oral = false`, `withdrawn_flag = false`, `pref_name = null` (`CHEMBL105112`).
- **ClinicalTrials.gov v2:** 0 matching clinical trials.
- **OpenFDA Drug Labels:** 0 matching approved/OTC drug labels for `CHEMBL105112`.
- **Human PK Parameters:** 0 human PK records (Cmax = N/A, fu = N/A, oral %F = N/A, t1/2 = N/A).
- **PubChem PUG-REST:** CID 30549438 (`InChIKey`: `VMEGRKXIKDXDAF-UHFFFAOYSA-N`).

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / MW:** `C18H13N3O3` | `MW = 319.32 g/mol`
- **Lipophilicity & Polarity:** `ALogP = 2.84` | `TPSA = 76.3 A^2`
- **H-Bonding & Flexibility:** `HBD = 0` | `HBA = 5` | `RotB = 3`
- **Drug-Likeness:** `Ro5 violations = 0` | `QED = 0.6938`
- **PAINS / Brenk Alerts:** PAINS: None (0) | Brenk: phthalimide

### 3. Preclinical Bioactivity, Off-Target & ADMET Evidence
- **Structural & Toxic Alert:** RDKit Brenk screening flags `phthalimide` (electrophilic isoindole-1,3-dione motif associated with hydrolysis/nucleophilic reactivity and thalidomide-class teratogenic/toxicology alerts).
- **ChEMBL Bioactivities:** Four mouse (`CHEMBL375`) analgesic writhing measurements in `CHEMBL1130654` (`PMID:9873678`): `80.5%` inhibition at 6.25 mg/kg, `76.5%` at 3.12 mg/kg (`ID50 = 3.1` mg/kg), and `12.1%` at 1.56 mg/kg. No quantitative nM target binding or human PK/Cmax/fu/%F data exist.

### 4. Verdict Rationale
- **Assigned Verdict:** `PK_SAFETY_BLOCK` (target `15pgdh`, docking consensus `-10.166 kcal/mol`).