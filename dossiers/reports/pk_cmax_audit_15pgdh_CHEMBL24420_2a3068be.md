<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL24420 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL24420 (`CHEMBL24420`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Clinical & Human PK Coverage (Live API Verification)
- **ClinicalTrials.gov v2:** 0 studies (`query.term` for `CHEMBL24420` / synonyms).
- **OpenFDA Drug Labels:** 0 records (HTTP 404 for `CHEMBL24420`).
- **EuropePMC (PK/Clinical):** 0 hits (`hitCount: 0`); **ChEMBL Mechanisms/Indications:** 0 / 0.
- **Human PK Parameters:** Cmax = N/A (0 human data), fu = N/A, %F = N/A.

### 2. Physicochemical & RDKit Structural Alert Profile
- **PubChem CID:** `44275008` | **InChIKey:** `XGYOTKJXTADFEU-UHFFFAOYSA-N`
- **RDKit Descriptors:** MW = 368.27 Da, ALogP = 2.5, TPSA = 93.53 A^2, HBD = 1, HBA = 5, RotB = 3, Ro5 violations = 0, QED = 0.8405
- **Structural Alerts:** PAINS = []; Brenk = ['phthalimide']; Extended = BRENK: phthalimide; CHEMBL_Dundee: phthalimide; CHEMBL_Glaxo: R25 Triacyloximes; CHEMBL_MLSMR: triacyloxime, Hetero_hetero; CHEMBL_SureChEMBL: Triacyloxime

### 3. Safety Block Basis & ChEMBL Bioactivities
CHEMBL24420 (PubChem CID 44275008) carries a reactive N-hydroxysuccinimide (NHS) carbamate / triacyloxime warhead triggering BRENK `phthalimide`, CHEMBL_Dundee `phthalimide`, CHEMBL_Glaxo `R25 Triacyloximes`, CHEMBL_MLSMR `triacyloxime`/`Hetero_hetero`, and CHEMBL_SureChEMBL `Triacyloxime`. In ChEMBL assay CHEMBL706430 (doc CHEMBL1123501, PMID:3643283), it exhibits potent covalent inactivation of human Neutrophil elastase (K obs / 1 = 13500.0 M-1 s-1), creating severe irreversible off-target proteolysis/acylation risk.

**Verified ChEMBL Records (1 total; PMID:3643283):**
- `CHEMBL706430` (`CHEMBL1123501`): Neutrophil elastase (Homo sapiens) — K obs / 1 = 13500.0 M-1 s-1