<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3318604 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL3318604 (`CHEMBL3318604`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Clinical & Human PK Coverage (Live API Verification)
- **ClinicalTrials.gov v2:** 0 studies (`query.term` for `CHEMBL3318604` / synonyms).
- **OpenFDA Drug Labels:** 0 records (HTTP 404 for `CHEMBL3318604`).
- **EuropePMC (PK/Clinical):** 0 hits (`hitCount: 0`); **ChEMBL Mechanisms/Indications:** 0 / 0.
- **Human PK Parameters:** Cmax = N/A (0 human data), fu = N/A, %F = N/A.

### 2. Physicochemical & RDKit Structural Alert Profile
- **PubChem CID:** `118526739` | **InChIKey:** `DCDUAPIMELMNRT-UHFFFAOYSA-N`
- **RDKit Descriptors:** MW = 334.42 Da, ALogP = 3.13, TPSA = 41.37 A^2, HBD = 0, HBA = 3, RotB = 2, Ro5 violations = 0, QED = 0.7229
- **Structural Alerts:** PAINS = []; Brenk = []; Extended = None in RDKit PAINS/Brenk/BMS/Dundee/Glaxo/MLSMR/SureChEMBL/NIH

### 3. Safety Block Basis & ChEMBL Bioactivities
CHEMBL3318604 (PubChem CID 118526739; PD137015) is an irreversible covalent serine-hydrolase acylating agent (CHEMBL3370249, doc CHEMBL3352336, PMID:25037918: irreversible rat FAAH Ki = 130.0 nM after 3 h preincubation). In doc CHEMBL4316626 (PMID:30879861), FP-rhodamine brain proteome profiling confirms broad nanomolar off-target inactivation: mouse ABHD6 IC50 = 10.0 nM (pChEMBL 8.00, CHEMBL4321418), mouse MGLL IC50 = 920.0 nM (CHEMBL4321417), and mouse FAAH IC50 = 960.0 nM (CHEMBL4321416).

**Verified ChEMBL Records (9 total; PMID:25037918, PMID:30879861):**
- `CHEMBL3370247` (`CHEMBL3352336`): No relevant target (None) — Retention_time = 3.896 min
- `CHEMBL3370249` (`CHEMBL3352336`): Fatty-acid amide hydrolase 1 (Rattus norvegicus) — Ki = 130.0 nM
- `CHEMBL4321415` (`CHEMBL4316626`): Unchecked (None) — Ki = 130.0 nM
- `CHEMBL4321416` (`CHEMBL4316626`): Fatty-acid amide hydrolase 1 (Mus musculus) — IC50 = 960.0 nM
- `CHEMBL4321417` (`CHEMBL4316626`): Monoglyceride lipase (Mus musculus) — IC50 = 920.0 nM
- `CHEMBL4321418` (`CHEMBL4316626`): Monoacylglycerol lipase ABHD6 (Mus musculus) — IC50 = 10.0 nM
- *(+3 additional ChEMBL activity records verified)*