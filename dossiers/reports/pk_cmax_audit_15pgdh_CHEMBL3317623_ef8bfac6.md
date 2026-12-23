<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3317623 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL3317623 (`15pgdh_CHEMBL3317623`)

### 1. Clinical & Human PK Coverage
- **ChEMBL Molecule Status:** `max_phase = null`, `oral = false`, `withdrawn_flag = false`, `pref_name = null` (`CHEMBL3317623`).
- **ClinicalTrials.gov v2:** 0 matching clinical trials.
- **OpenFDA Drug Labels:** 0 matching approved/OTC drug labels for `CHEMBL3317623`.
- **Human PK Parameters:** 0 human PK records (Cmax = N/A, fu = N/A, oral %F = N/A, t1/2 = N/A).
- **PubChem PUG-REST:** No PubChem CID found by InChIKey (`InChIKey`: `SQJOFJIMEYBNGW-SHTZXODSSA-N`).

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / MW:** `C18H24N2O5S` | `MW = 380.47 g/mol`
- **Lipophilicity & Polarity:** `ALogP = 2.55` | `TPSA = 101.66 A^2`
- **H-Bonding & Flexibility:** `HBD = 2` | `HBA = 6` | `RotB = 5`
- **Drug-Likeness:** `Ro5 violations = 0` | `QED = 0.8265`
- **PAINS / Brenk Alerts:** PAINS: None (0) | Brenk: None (0)

### 3. Preclinical Bioactivity, Off-Target & ADMET Evidence
- **Potent Off-Target Block:** ChEMBL records potent inhibition of human recombinant Phosphatidylinositol 4-kinase type 3-beta (PI4KIIIbeta, `CHEMBL612545`, `CHEMBL3351967`, `PMID:25065492`) with `IC50 = 414.0 nM` (`pChEMBL = 6.38`), alongside HCV genotype 1b replicon (`CHEMBL379`) `EC50 = 3211.0 nM` (`pChEMBL = 5.49`), HuH7 MTT `CC50 > 31000.0 nM`, and therapeutic index `> 1000.0`. Sub-micromolar PI4KIIIbeta inhibition disrupts essential host Golgi/phosphoinositide trafficking and carries known immunosuppressive/organ toxicity liability.
- **PK / Exposure Gap:** Zero human clinical trials, zero human Cmax/fu/%F, and no in vivo PK/hERG data.

### 4. Verdict Rationale
- **Assigned Verdict:** `PK_SAFETY_BLOCK` (target `15pgdh`, docking consensus `-10.11 kcal/mol`).