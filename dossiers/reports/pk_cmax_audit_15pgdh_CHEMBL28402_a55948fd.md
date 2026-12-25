<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL28402 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL28402 (`CHEMBL28402`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Clinical & Human PK Coverage (Live API Verification)
- **ClinicalTrials.gov v2:** 0 studies (`query.term` for `CHEMBL28402` / synonyms).
- **OpenFDA Drug Labels:** 0 records (HTTP 404 for `CHEMBL28402`).
- **EuropePMC (PK/Clinical):** 0 hits (`hitCount: 0`); **ChEMBL Mechanisms/Indications:** 0 / 0.
- **Human PK Parameters:** Cmax = N/A (0 human data), fu = N/A, %F = N/A.

### 2. Physicochemical & RDKit Structural Alert Profile
- **PubChem CID:** `12690839` | **InChIKey:** `VNYUHZUPVNGOMR-UHFFFAOYSA-N`
- **RDKit Descriptors:** MW = 354.29 Da, ALogP = 1.88, TPSA = 87.37 A^2, HBD = 0, HBA = 5, RotB = 2, Ro5 violations = 0, QED = 0.7013
- **Structural Alerts:** PAINS = []; Brenk = []; Extended = CHEMBL_BMS: triamide; CHEMBL_SureChEMBL: Phenylester; NIH: triamide

### 3. Safety Block Basis & ChEMBL Bioactivities
CHEMBL28402 (PubChem CID 12690839) is an N1-carbamoyl-N3-benzoyl-5-fluorouracil prodrug triggering CHEMBL_BMS `triamide`, NIH `triamide`, and CHEMBL_SureChEMBL `Phenylester` alerts. In doc CHEMBL1121361 (PMID:7452684), it exhibits cytotoxic antitumor activity in murine P388 leukemia (T/C = 119.0 % at 100 mg/kg i.p. in CHEMBL742809; T/C = 112.0 % at 50 mg/kg in CHEMBL742813; T/C = 107.0 % at 200 mg/kg in CHEMBL742811).

**Verified ChEMBL Records (4 total; PMID:7452684):**
- `CHEMBL742811` (`CHEMBL1121361`): P388 (Mus musculus) — T/C = 107.0 %
- `CHEMBL742809` (`CHEMBL1121361`): P388 (Mus musculus) — T/C = 119.0 %
- `CHEMBL742813` (`CHEMBL1121361`): Mus musculus (Mus musculus) — T/C = 112.0 %
- `CHEMBL742812` (`CHEMBL1121361`): P388 (Mus musculus) — T/C = 99.0 %