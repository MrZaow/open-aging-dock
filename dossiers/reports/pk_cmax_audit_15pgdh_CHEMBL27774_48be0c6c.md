<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL27774 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL27774 (`CHEMBL27774`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Clinical & Human PK Coverage (Live API Verification)
- **ClinicalTrials.gov v2:** 0 studies (`query.term` for `CHEMBL27774` / synonyms).
- **OpenFDA Drug Labels:** 0 records (HTTP 404 for `CHEMBL27774`).
- **EuropePMC (PK/Clinical):** 0 hits (`hitCount: 0`); **ChEMBL Mechanisms/Indications:** 0 / 0.
- **Human PK Parameters:** Cmax = N/A (0 human data), fu = N/A, %F = N/A.

### 2. Physicochemical & RDKit Structural Alert Profile
- **PubChem CID:** `12690847` | **InChIKey:** `XAYDLLPRXCBQKK-UHFFFAOYSA-N`
- **RDKit Descriptors:** MW = 368.32 Da, ALogP = 2.19, TPSA = 87.37 A^2, HBD = 0, HBA = 5, RotB = 2, Ro5 violations = 0, QED = 0.692
- **Structural Alerts:** PAINS = []; Brenk = []; Extended = CHEMBL_BMS: triamide; CHEMBL_SureChEMBL: Phenylester; NIH: triamide

### 3. Safety Block Basis & ChEMBL Bioactivities
CHEMBL27774 (PubChem CID 12690847) is an N1-carbamoyl-N3-(2-methylbenzoyl)-5-fluorouracil prodrug triggering CHEMBL_BMS `triamide`, NIH `triamide`, and CHEMBL_SureChEMBL `Phenylester` alerts. In doc CHEMBL1121361 (PMID:7452684), it demonstrates cytotoxic antimetabolite activity against murine P388 leukemia (T/C = 135.0 % at 200 mg/kg i.p. in CHEMBL742811; T/C = 129.0 % at 100 mg/kg i.p. in CHEMBL742809), precluding non-oncology geriatric use.

**Verified ChEMBL Records (4 total; PMID:7452684):**
- `CHEMBL742811` (`CHEMBL1121361`): P388 (Mus musculus) — T/C = 135.0 %
- `CHEMBL742809` (`CHEMBL1121361`): P388 (Mus musculus) — T/C = 129.0 %
- `CHEMBL742813` (`CHEMBL1121361`): Mus musculus (Mus musculus) — T/C = 106.0 %
- `CHEMBL742812` (`CHEMBL1121361`): P388 (Mus musculus) — T/C = 100.0 %