<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3318670 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL3318670 (`CHEMBL3318670`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Clinical & Human PK Coverage (Live API Verification)
- **ClinicalTrials.gov v2:** 0 studies (`query.term` for `CHEMBL3318670` / synonyms).
- **OpenFDA Drug Labels:** 0 records (HTTP 404 for `CHEMBL3318670`).
- **EuropePMC (PK/Clinical):** 0 hits (`hitCount: 0`); **ChEMBL Mechanisms/Indications:** 0 / 0.
- **Human PK Parameters:** Cmax = N/A (0 human data), fu = N/A, %F = N/A.

### 2. Physicochemical & RDKit Structural Alert Profile
- **PubChem CID:** `118709046` | **InChIKey:** `CHIDRTKKYGZDAT-UHFFFAOYSA-N`
- **RDKit Descriptors:** MW = 333.35 Da, ALogP = 3.52, TPSA = 77.14 A^2, HBD = 0, HBA = 5, RotB = 5, Ro5 violations = 0, QED = 0.7138
- **Structural Alerts:** PAINS = []; Brenk = []; Extended = CHEMBL_BMS: acyl_pyrazole; NIH: acyl_pyrazole

### 3. Safety Block Basis & ChEMBL Bioactivities
CHEMBL3318670 (PubChem CID 118709046) carries an activated pyrazole-leaving-group carbamate triggering CHEMBL_BMS `acyl_pyrazole` and NIH `acyl_pyrazole` structural alerts. In doc CHEMBL4316626 (PMID:30879861; also CHEMBL3352336 PMID:25037918), assay CHEMBL4321415 (target `Unchecked`, 3 h preincubation with recombinant rat FAAH) measures Ki = 145.0 nM (pChEMBL 6.84), consistent with covalent serine-hydrolase acylation.

**Verified ChEMBL Records (2 total; PMID:25037918, PMID:30879861):**
- `CHEMBL3370247` (`CHEMBL3352336`): No relevant target (None) — Retention_time = 3.912 min
- `CHEMBL4321415` (`CHEMBL4316626`): Unchecked (None) — Ki = 145.0 nM