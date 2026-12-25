<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL30247 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL30247 (`CHEMBL30247`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Clinical & Human PK Coverage (Live API Verification)
- **ClinicalTrials.gov v2:** 0 studies (`query.term` for `CHEMBL30247` / synonyms).
- **OpenFDA Drug Labels:** 0 records (HTTP 404 for `CHEMBL30247`).
- **EuropePMC (PK/Clinical):** 0 hits (`hitCount: 0`); **ChEMBL Mechanisms/Indications:** 0 / 0.
- **Human PK Parameters:** Cmax = N/A (0 human data), fu = N/A, %F = N/A.

### 2. Physicochemical & RDKit Structural Alert Profile
- **PubChem CID:** `2594877` | **InChIKey:** `OFAAPWXDZVKVFC-GXDHUFHOSA-N`
- **RDKit Descriptors:** MW = 252.29 Da, ALogP = 4.04, TPSA = 17.07 A^2, HBD = 0, HBA = 1, RotB = 1, Ro5 violations = 0, QED = 0.7
- **Structural Alerts:** PAINS = []; Brenk = ['Michael_acceptor_1']; Extended = BRENK: Michael_acceptor_1; CHEMBL_Dundee: Michael acceptor; CHEMBL_MLSMR: Ketone, vinyl michael acceptor1

### 3. Safety Block Basis & ChEMBL Bioactivities
CHEMBL30247 (PubChem CID 2594877; NSC636722) triggers BRENK `Michael_acceptor_1`, CHEMBL_Dundee `Michael acceptor`, and CHEMBL_MLSMR `Ketone`/`vinyl michael acceptor1` alerts. In doc CHEMBL1132632 (PMID:10212121), it shows broad leukemia cytotoxicity against human CCRF-CEM (IC50 = 8010.0 nM, pChEMBL 5.10, CHEMBL653782), human MOLT-4 (IC50 = 11900.0 nM, pChEMBL 4.92, CHEMBL729374), murine P388 (IC50 = 31100.0 nM, CHEMBL757906), and murine L1210 (IC50 = 61200.0 nM, CHEMBL872509).

**Verified ChEMBL Records (8 total; PMID:10212121):**
- `CHEMBL757906` (`CHEMBL1132632`): P388 (Mus musculus) — IC50 = 31100.0 nM
- `CHEMBL872509` (`CHEMBL1132632`): L1210 (Mus musculus) — IC50 = 61200.0 nM
- `CHEMBL729374` (`CHEMBL1132632`): MOLT-4 (Homo sapiens) — IC50 = 11900.0 nM
- `CHEMBL653782` (`CHEMBL1132632`): CCRF-CEM (Homo sapiens) — IC50 = 8010.0 nM
- `CHEMBL757448` (`CHEMBL1132632`): P388 (Mus musculus) — AP = 20.9 uM
- `CHEMBL704364` (`CHEMBL1132632`): L1210 (Mus musculus) — AP = 135.0 uM
- *(+2 additional ChEMBL activity records verified)*