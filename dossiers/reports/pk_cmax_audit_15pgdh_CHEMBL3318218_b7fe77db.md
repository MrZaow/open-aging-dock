<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3318218 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL3318218 (`CHEMBL3318218`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Clinical & Human PK Coverage (Live API Verification)
- **ClinicalTrials.gov v2:** 0 studies (`query.term` for `CHEMBL3318218` / synonyms).
- **OpenFDA Drug Labels:** 0 records (HTTP 404 for `CHEMBL3318218`).
- **EuropePMC (PK/Clinical):** 0 hits (`hitCount: 0`); **ChEMBL Mechanisms/Indications:** 0 / 0.
- **Human PK Parameters:** Cmax = N/A (0 human data), fu = N/A, %F = N/A.

### 2. Physicochemical & RDKit Structural Alert Profile
- **PubChem CID:** `118708725` | **InChIKey:** `XPJSDAVSTGFBKS-UHFFFAOYSA-N`
- **RDKit Descriptors:** MW = 325.32 Da, ALogP = 2.18, TPSA = 99.77 A^2, HBD = 3, HBA = 5, RotB = 4, Ro5 violations = 0, QED = 0.6385
- **Structural Alerts:** PAINS = []; Brenk = ['cumarine']; Extended = BRENK: cumarine; CHEMBL_Dundee: cumarine

### 3. Safety Block Basis & ChEMBL Bioactivities
CHEMBL3318218 (PubChem CID 118708725) triggers BRENK `cumarine` and CHEMBL_Dundee `cumarine` alerts. In doc CHEMBL4017540 (PMID:28976752), it potently inhibits human Aldo-keto reductase family 1 member B10 (AKR1B10 IC50 = 20.0 nM, pChEMBL 7.70 in CHEMBL4020427) and AKR1B1 (IC50 = 98.0 nM, pChEMBL 7.01 in CHEMBL4020428). AKR1B1 directly metabolizes prostaglandins via an NAD(P)H cofactor, causing severe off-target prostaglandin pathway confounding.

**Verified ChEMBL Records (8 total; PMID:25011038, PMID:28976752):**
- `CHEMBL3377001` (`CHEMBL3352361`): No relevant target (None) — Inhibition: NR
- `CHEMBL3377000` (`CHEMBL3352361`): No relevant target (None) — Inhibition: NR
- `CHEMBL3377002` (`CHEMBL3352361`): No relevant target (None) — Activity = 71.5 %
- `CHEMBL3377003` (`CHEMBL3352361`): No relevant target (None) — Activity = 19.8 microM/s
- `CHEMBL3377004` (`CHEMBL3352361`): No relevant target (None) — K = 15.26 /nM/s
- `CHEMBL4020427` (`CHEMBL4017540`): Aldo-keto reductase family 1 member B10 (Homo sapiens) — IC50 = 20.0 nM
- *(+2 additional ChEMBL activity records verified)*