<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3318661 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL3318661 (`CHEMBL3318661`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Clinical & Human PK Coverage (Live API Verification)
- **ClinicalTrials.gov v2:** 0 studies (`query.term` for `CHEMBL3318661` / synonyms).
- **OpenFDA Drug Labels:** 0 records (HTTP 404 for `CHEMBL3318661`).
- **EuropePMC (PK/Clinical):** 0 hits (`hitCount: 0`); **ChEMBL Mechanisms/Indications:** 0 / 0.
- **Human PK Parameters:** Cmax = N/A (0 human data), fu = N/A, %F = N/A.

### 2. Physicochemical & RDKit Structural Alert Profile
- **PubChem CID:** `118709037` | **InChIKey:** `INMHBEVVMXXLKV-UHFFFAOYSA-N`
- **RDKit Descriptors:** MW = 318.34 Da, ALogP = 3.3, TPSA = 79.94 A^2, HBD = 1, HBA = 4, RotB = 4, Ro5 violations = 0, QED = 0.8001
- **Structural Alerts:** PAINS = []; Brenk = []; Extended = None in RDKit PAINS/Brenk/BMS/Dundee/Glaxo/MLSMR/SureChEMBL/NIH

### 3. Safety Block Basis & ChEMBL Bioactivities
CHEMBL3318661 (PubChem CID 118709037) belongs to the covalent N-acylpyrazole serine-hydrolase inhibitor series (docs CHEMBL3352336 PMID:25037918 and CHEMBL4316626 PMID:30879861). In assay CHEMBL4321415 (target `Unchecked`, 3 h preincubation with recombinant rat FAAH deltaTM), it shows potent off-target inhibition (Ki = 9.8 nM, pChEMBL 8.01), indicating covalent serine-hydrolase acylation incompatible with reversible 15-PGDH docking.

**Verified ChEMBL Records (2 total; PMID:25037918, PMID:30879861):**
- `CHEMBL3370247` (`CHEMBL3352336`): No relevant target (None) — Retention_time = 4.022 min
- `CHEMBL4321415` (`CHEMBL4316626`): Unchecked (None) — Ki = 9.8 nM