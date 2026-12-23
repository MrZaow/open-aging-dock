<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3318023 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL3318023 (`15pgdh_CHEMBL3318023`)

### 1. Clinical & Human PK Coverage
- **ChEMBL Molecule Status:** `max_phase = null`, `oral = false`, `withdrawn_flag = false`, `pref_name = null` (`CHEMBL3318023`).
- **ClinicalTrials.gov v2:** 0 matching clinical trials.
- **OpenFDA Drug Labels:** 0 matching approved/OTC drug labels for `CHEMBL3318023`.
- **Human PK Parameters:** 0 human PK records (Cmax = N/A, fu = N/A, oral %F = N/A, t1/2 = N/A).
- **PubChem PUG-REST:** CID 53239373 (`InChIKey`: `YGLAORIVGOGYSS-UHFFFAOYSA-N`).

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / MW:** `C18H18N4O2` | `MW = 322.37 g/mol`
- **Lipophilicity & Polarity:** `ALogP = 3.45` | `TPSA = 76.14 A^2`
- **H-Bonding & Flexibility:** `HBD = 2` | `HBA = 4` | `RotB = 4`
- **Drug-Likeness:** `Ro5 violations = 0` | `QED = 0.7712`
- **PAINS / Brenk Alerts:** PAINS: None (0) | Brenk: None (0)

### 3. Preclinical Bioactivity, Off-Target & ADMET Evidence
- **ChEMBL Kinase & Cellular Profile:** Thirteen measurements in `CHEMBL3351448` (`PMID:25022204`): `CHEMBL4040` (ERK2) `IC50 = 1130.0 nM` (`pChEMBL = 5.95`), `CHEMBL2185` (Aurora kinase B) `IC50 = 2230.0 nM` (`pChEMBL = 5.65`), `CHEMBL1862` (ABL1) `IC50 = 20840.0 nM`, `CHEMBL2147` (PIM1) `IC50 = 37100.0 nM`, and `IC50 > 100000.0 nM` on HIPK1 (`CHEMBL5427`), VEGFR2 (`CHEMBL279`), TrkA (`CHEMBL2815`), and YES (`CHEMBL2073`). Antiproliferative `IC50` was `15880.0 nM` in HCT116 and `> 50000.0 nM` in MDA-MB-468 (`CHEMBL614335`), PC3, A549 (`CHEMBL392`), and U87MG.
- **PK / Exposure Status:** All off-targets exceed 1 uM and RDKit alerts are 0, but 0 human trials, 0 experimental PK/Cmax/fu/%F data, and unmeasured hERG/microsomal clearance place it in `PK_LOW_EXPOSURE`.

### 4. Verdict Rationale
- **Assigned Verdict:** `PK_LOW_EXPOSURE` (target `15pgdh`, docking consensus `-10.159 kcal/mol`).