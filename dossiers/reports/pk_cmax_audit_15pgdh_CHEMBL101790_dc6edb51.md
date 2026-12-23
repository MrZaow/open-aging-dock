<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL101790 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL101790 (`15pgdh_CHEMBL101790`)

### 1. Clinical & Human PK Coverage
- **ChEMBL Molecule Status:** `max_phase = null`, `oral = false`, `withdrawn_flag = false`, `pref_name = null` (`CHEMBL101790`).
- **ClinicalTrials.gov v2:** 0 matching clinical trials.
- **OpenFDA Drug Labels:** 0 matching approved/OTC drug labels for `CHEMBL101790`.
- **Human PK Parameters:** 0 human PK records (Cmax = N/A, fu = N/A, oral %F = N/A, t1/2 = N/A).
- **PubChem PUG-REST:** CID 14762577 (`InChIKey`: `ZBRBLQSAXCDRTG-UHFFFAOYSA-N`).

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / MW:** `C22H28N2O` | `MW = 336.48 g/mol`
- **Lipophilicity & Polarity:** `ALogP = 3.68` | `TPSA = 32.34 A^2`
- **H-Bonding & Flexibility:** `HBD = 1` | `HBA = 2` | `RotB = 6`
- **Drug-Likeness:** `Ro5 violations = 0` | `QED = 0.8726`
- **PAINS / Brenk Alerts:** PAINS: None (0) | Brenk: None (0)

### 3. Preclinical Bioactivity, Off-Target & ADMET Evidence
- **Bioactivity & Selectivity Profile:** ChEMBL records 3 measurements from `CHEMBL1125003` (`PMID:1977909`) and `CHEMBL3046096`: antagonism of histamine H1 receptor (`CHEMBL3943`) in guinea pig ileum with `IC50 = 1071.0 nM` (`pChEMBL = 5.97`; `0.4 ug.mL-1`; `1.071 uM/L`). No sub-micromolar off-target, cytotoxicity, or hERG data are available.
- **Exposure & PK Gap:** Zero clinical trials, zero human Cmax/fu/%F/t1/2 measurements, and zero experimental ADMET assays in ChEMBL. Low `TPSA = 32.34 A^2` and 4-benzylpiperidine basic amine motif warrant future hERG/CNS-penetration screening before progression.

### 4. Verdict Rationale
- **Assigned Verdict:** `PK_LOW_EXPOSURE` (target `15pgdh`, docking consensus `-10.18 kcal/mol`).