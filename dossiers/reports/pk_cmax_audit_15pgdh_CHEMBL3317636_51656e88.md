<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3317636 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL3317636 (`CHEMBL3317636`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Clinical & Human PK Coverage (Live API Verification)
- **ClinicalTrials.gov v2:** 0 studies (`query.term` for `CHEMBL3317636` / synonyms).
- **OpenFDA Drug Labels:** 0 records (HTTP 404 for `CHEMBL3317636`).
- **EuropePMC (PK/Clinical):** 0 hits (`hitCount: 0`); **ChEMBL Mechanisms/Indications:** 0 / 0.
- **Human PK Parameters:** Cmax = N/A (0 human data), fu = N/A, %F = N/A.

### 2. Physicochemical & RDKit Structural Alert Profile
- **PubChem CID:** `118708292` | **InChIKey:** `MHRDVQUQWWCFAY-UHFFFAOYSA-N`
- **RDKit Descriptors:** MW = 409.47 Da, ALogP = 4.21, TPSA = 105.22 A^2, HBD = 1, HBA = 6, RotB = 6, Ro5 violations = 0, QED = 0.6538
- **Structural Alerts:** PAINS = []; Brenk = []; Extended = CHEMBL_MLSMR: Hetero_hetero

### 3. Safety Block Basis & ChEMBL Bioactivities
CHEMBL3317636 (PubChem CID 118708292) triggers CHEMBL_MLSMR `Hetero_hetero` and in doc CHEMBL3351967 (PMID:25065492) exhibits nanomolar inhibition of human recombinant Phosphatidylinositol 4-kinase type 3-beta (PI4KIIIbeta, IC50 = 11.0 nM, pChEMBL 7.96 in CHEMBL3377532, annotated target `Unchecked`) and HCV replicon antiviral EC50 < 30.0 nM (CHEMBL3377533; HuH7 MTT CC50 > 31000.0 nM in CHEMBL3377536). Potent PI4KIIIbeta blockade disrupts essential host Golgi trafficking.

**Verified ChEMBL Records (4 total; PMID:25065492):**
- `CHEMBL3377536` (`CHEMBL3351967`): ADMET (None) — CC50 > 31000.0 nM
- `CHEMBL3377533` (`CHEMBL3351967`): Hepatitis C virus (Hepacivirus hominis) — EC50 < 30.0 nM
- `CHEMBL3377532` (`CHEMBL3351967`): Unchecked (None) — IC50 = 11.0 nM
- `CHEMBL3378136` (`CHEMBL3351967`): ADMET (None) — Ratio CC50/EC50 > 1000.0