<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3318667 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL3318667 (`CHEMBL3318667`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Clinical & Human PK Coverage (Live API Verification)
- **ClinicalTrials.gov v2:** 0 studies (`query.term` for `CHEMBL3318667` / synonyms).
- **OpenFDA Drug Labels:** 0 records (HTTP 404 for `CHEMBL3318667`).
- **EuropePMC (PK/Clinical):** 0 hits (`hitCount: 0`); **ChEMBL Mechanisms/Indications:** 0 / 0.
- **Human PK Parameters:** Cmax = N/A (0 human data), fu = N/A, %F = N/A.

### 2. Physicochemical & RDKit Structural Alert Profile
- **PubChem CID:** `118709043` | **InChIKey:** `GHMJQEZJMFDIOS-UHFFFAOYSA-N`
- **RDKit Descriptors:** MW = 332.36 Da, ALogP = 3.09, TPSA = 79.94 A^2, HBD = 1, HBA = 4, RotB = 5, Ro5 violations = 0, QED = 0.7784
- **Structural Alerts:** PAINS = []; Brenk = []; Extended = None in RDKit PAINS/Brenk/BMS/Dundee/Glaxo/MLSMR/SureChEMBL/NIH

### 3. Safety Block Basis & ChEMBL Bioactivities
CHEMBL3318667 (PubChem CID 118709043) is a covalent N-acylpyrazole serine-hydrolase inhibitor (PMID:25037918, PMID:30879861). In doc CHEMBL4316626, it potently inhibits recombinant rat FAAH (Ki = 17.0 nM, pChEMBL 7.77 in CHEMBL4321415, 3 h preincubation, target `Unchecked`) as well as mouse brain proteome FAAH (IC50 = 60.0 nM, pChEMBL 7.22, CHEMBL4321416) and MGLL (IC50 = 100.0 nM, pChEMBL 7.00, CHEMBL4321417).

**Verified ChEMBL Records (6 total; PMID:25037918, PMID:30879861):**
- `CHEMBL3370247` (`CHEMBL3352336`): No relevant target (None) — Retention_time = 3.877 min
- `CHEMBL4321415` (`CHEMBL4316626`): Unchecked (None) — Ki = 17.0 nM
- `CHEMBL4321416` (`CHEMBL4316626`): Fatty-acid amide hydrolase 1 (Mus musculus) — IC50 = 60.0 nM
- `CHEMBL4321417` (`CHEMBL4316626`): Monoglyceride lipase (Mus musculus) — IC50 = 100.0 nM
- `CHEMBL4321418` (`CHEMBL4316626`): Monoacylglycerol lipase ABHD6 (Mus musculus) — IC50: Not Determined
- `CHEMBL4321419` (`CHEMBL4316626`): Neutral cholesterol ester hydrolase 1 (Mus musculus) — IC50 > 100000.0 nM