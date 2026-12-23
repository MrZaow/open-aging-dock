<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL122425 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL122425 (`15pgdh_CHEMBL122425`)

### 1. Clinical & Human PK Coverage
- **ChEMBL Molecule Status:** `max_phase = null`, `oral = false`, `withdrawn_flag = false`, `pref_name = null` (`CHEMBL122425`).
- **ClinicalTrials.gov v2:** 0 matching clinical trials.
- **OpenFDA Drug Labels:** 0 matching approved/OTC drug labels for `CHEMBL122425`.
- **Human PK Parameters:** 0 human PK records (Cmax = N/A, fu = N/A, oral %F = N/A, t1/2 = N/A).
- **PubChem PUG-REST:** CID 10758132 (`InChIKey`: `GGMGOJAMKUNERH-LEWJYISDSA-N`).

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / MW:** `C22H27NO` | `MW = 321.46 g/mol`
- **Lipophilicity & Polarity:** `ALogP = 4.75` | `TPSA = 20.31 A^2`
- **H-Bonding & Flexibility:** `HBD = 0` | `HBA = 2` | `RotB = 6`
- **Drug-Likeness:** `Ro5 violations = 0` | `QED = 0.7159`
- **PAINS / Brenk Alerts:** PAINS: None (0) | Brenk: None (0)

### 3. Preclinical Bioactivity, Off-Target & ADMET Evidence
- **Potent hERG & CNS Off-Target Block:** ChEMBL records potent binding to human hERG (`CHEMBL240`, `[3H]dofetilide` displacement in HEK293 membranes) with `Ki = 238.0 nM` (`pChEMBL = 6.62`, `CHEMBL4431349`, `PMID:27524311`), creating high QT-prolongation/arrhythmia risk. It also potently binds rat brain neuronal nicotinic acetylcholine receptors (`CHEMBL2094110`, `Ki = 110.0 nM`, `pChEMBL = 6.96`, `CHEMBL1132385`, `PMID:10479304`), DAT (`CHEMBL338`, `Ki = 1570.0 nM`), and SERT (`CHEMBL313`, `Ki = 3600.0 nM`).
- **PK / Exposure Status:** High lipophilicity (`ALogP = 4.75`) and ultra-low `TPSA = 20.31 A^2` favor CNS entry and cardiac ion-channel partitioning; zero human PK/Cmax/fu/%F data.

### 4. Verdict Rationale
- **Assigned Verdict:** `PK_SAFETY_BLOCK` (target `15pgdh`, docking consensus `-10.134 kcal/mol`).