<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL24360 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL24360 (`CHEMBL24360`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Clinical & Human PK Coverage (Live API Verification)
- **ClinicalTrials.gov v2:** 0 studies (`query.term` for `CHEMBL24360` / synonyms).
- **OpenFDA Drug Labels:** 0 records (HTTP 404 for `CHEMBL24360`).
- **EuropePMC (PK/Clinical):** 0 hits (`hitCount: 0`); **ChEMBL Mechanisms/Indications:** 0 / 0.
- **Human PK Parameters:** Cmax = N/A (0 human data), fu = N/A, %F = N/A.

### 2. Physicochemical & RDKit Structural Alert Profile
- **PubChem CID:** `2825912` | **InChIKey:** `KAMLKZOGBXUSRS-UHFFFAOYSA-N`
- **RDKit Descriptors:** MW = 272.3 Da, ALogP = 4.0, TPSA = 34.14 A^2, HBD = 0, HBA = 2, RotB = 1, Ro5 violations = 0, QED = 0.6273
- **Structural Alerts:** PAINS = []; Brenk = ['beta-keto/anhydride']; Extended = BRENK: beta-keto/anhydride; CHEMBL_Dundee: beta-keto/anhydride; CHEMBL_MLSMR: Ketone, Dye 11, Dye 6

### 3. Safety Block Basis & ChEMBL Bioactivities
CHEMBL24360 (PubChem CID 2825912; synonym CCG-249825) is a planar tricyclic 2-phenyl-1,3-phenalenedione evaluated preclinically in rat RBL-1 5-lipoxygenase assays (CHEMBL619987; doc CHEMBL1126354, 1992, no IC50 reported). RDKit structural alert screening flags BRENK `beta-keto/anhydride`, CHEMBL_Dundee `beta-keto/anhydride`, and CHEMBL_MLSMR `Ketone`, `Dye 11`, and `Dye 6`, indicating redox/intercalation and reactive 1,3-dione liabilities.

**Verified ChEMBL Records (1 total; None indexed in ChEMBL docs):**
- `CHEMBL619987` (`CHEMBL1126354`): Polyunsaturated fatty acid 5-lipoxygenase (Rattus norvegicus) — IC50: NR