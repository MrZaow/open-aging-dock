<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL27049 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL27049 (`CHEMBL27049`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Clinical & Human PK Coverage (Live API Verification)
- **ClinicalTrials.gov v2:** 0 studies (`query.term` for `CHEMBL27049` / synonyms).
- **OpenFDA Drug Labels:** 0 records (HTTP 404 for `CHEMBL27049`).
- **EuropePMC (PK/Clinical):** 0 hits (`hitCount: 0`); **ChEMBL Mechanisms/Indications:** 0 / 0.
- **Human PK Parameters:** Cmax = N/A (0 human data), fu = N/A, %F = N/A.

### 2. Physicochemical & RDKit Structural Alert Profile
- **PubChem CID:** `44276106` | **InChIKey:** `CPGFKGAVZKQYLK-UYRXBGFRSA-N`
- **RDKit Descriptors:** MW = 365.82 Da, ALogP = 5.15, TPSA = 66.4 A^2, HBD = 2, HBA = 2, RotB = 4, Ro5 violations = 1, QED = 0.6284
- **Structural Alerts:** PAINS = []; Brenk = ['Michael_acceptor_1']; Extended = BRENK: Michael_acceptor_1; CHEMBL_Dundee: Michael acceptor; CHEMBL_SureChEMBL: Vinyl_Halide

### 3. Safety Block Basis & ChEMBL Bioactivities
CHEMBL27049 (PubChem CID 44276106) contains a reactive electrophilic alpha-chloroacrylamide warhead triggering BRENK `Michael_acceptor_1`, CHEMBL_Dundee `Michael acceptor`, and CHEMBL_SureChEMBL `Vinyl_Halide`, combined with elevated lipophilicity (ALogP 5.15, 1 Ro5 violation). The sole ChEMBL entry (CHEMBL813607, doc CHEMBL1136689, PMID:12657276) reported no detectable human telomerase inhibition up to 50 uM.

**Verified ChEMBL Records (1 total; PMID:12657276):**
- `CHEMBL813607` (`CHEMBL1136689`): Telomerase reverse transcriptase (Homo sapiens) — IC50: Inhibition not detected