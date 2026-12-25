<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3309988 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL3309988 (`CHEMBL3309988`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Clinical & Human PK Coverage (Live API Verification)
- **ClinicalTrials.gov v2:** 0 studies (`query.term` for `CHEMBL3309988` / synonyms).
- **OpenFDA Drug Labels:** 0 records (HTTP 404 for `CHEMBL3309988`).
- **EuropePMC (PK/Clinical):** 0 hits (`hitCount: 0`); **ChEMBL Mechanisms/Indications:** 0 / 0.
- **Human PK Parameters:** Cmax = N/A (0 human data), fu = N/A, %F = N/A.

### 2. Physicochemical & RDKit Structural Alert Profile
- **PubChem CID:** `51036893` | **InChIKey:** `KSNWJWORHKIJDQ-UHFFFAOYSA-N`
- **RDKit Descriptors:** MW = 337.31 Da, ALogP = 2.32, TPSA = 87.56 A^2, HBD = 1, HBA = 6, RotB = 2, Ro5 violations = 0, QED = 0.6039
- **Structural Alerts:** PAINS = []; Brenk = []; Extended = None in RDKit PAINS/Brenk/BMS/Dundee/Glaxo/MLSMR/SureChEMBL/NIH

### 3. Safety Block Basis & ChEMBL Bioactivities
CHEMBL3309988 (PubChem CID 51036893) shows pH 7 thermodynamic solubility of 76000.0 nM (CHEMBL3381046) but carries potent off-target and cytotoxic liabilities in doc CHEMBL3352169 (PMID:24980703): inhibition of human Heat shock protein HSP 90-beta (Ki = 690.0 nM, pChEMBL 6.16 in CHEMBL3381049) and 72 h antiproliferative cytotoxicity in human A2780 ovarian cancer cells (IC50 = 5047.0 nM, pChEMBL 5.30 in CHEMBL3381044).

**Verified ChEMBL Records (3 total; PMID:24980703):**
- `CHEMBL3381044` (`CHEMBL3352169`): A2780 (Homo sapiens) — IC50 = 5047.0 nM
- `CHEMBL3381046` (`CHEMBL3352169`): No relevant target (None) — Solubility = 76000.0 nM
- `CHEMBL3381049` (`CHEMBL3352169`): Heat shock protein HSP 90-beta (Homo sapiens) — Ki = 690.0 nM