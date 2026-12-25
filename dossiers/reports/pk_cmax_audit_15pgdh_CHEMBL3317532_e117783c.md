<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3317532 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL3317532 (`CHEMBL3317532`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Clinical & Human PK Coverage (Live API Verification)
- **ClinicalTrials.gov v2:** 0 studies (`query.term` for `CHEMBL3317532` / synonyms).
- **OpenFDA Drug Labels:** 0 records (HTTP 404 for `CHEMBL3317532`).
- **EuropePMC (PK/Clinical):** 0 hits (`hitCount: 0`); **ChEMBL Mechanisms/Indications:** 0 / 0.
- **Human PK Parameters:** Cmax = N/A (0 human data), fu = N/A, %F = N/A.

### 2. Physicochemical & RDKit Structural Alert Profile
- **PubChem CID:** `118708192` | **InChIKey:** `UBSRTJRIDRFKIV-UHFFFAOYSA-N`
- **RDKit Descriptors:** MW = 292.29 Da, ALogP = 2.87, TPSA = 63.41 A^2, HBD = 0, HBA = 4, RotB = 2, Ro5 violations = 0, QED = 0.6813
- **Structural Alerts:** PAINS = []; Brenk = ['phthalimide']; Extended = BRENK: phthalimide; CHEMBL_Dundee: phthalimide

### 3. Safety Block Basis & ChEMBL Bioactivities
CHEMBL3317532 (PubChem CID 118708192) triggers BRENK `phthalimide` and CHEMBL_Dundee `phthalimide` alerts. In doc CHEMBL3351514 (PMID:25014748), it shows potent off-target CNS anticonvulsant activity in mice (MES MED50 = 30.0 mg kg-1 i.p. at 0.5 hr in CHEMBL3362929; 100.0 mg kg-1 at 4 hr in CHEMBL3362933; oral rat MES 50.0% at 30 mg/kg) and overt motor neurotoxicity in rat rotorod testing (MTD = 100.0 mg kg-1 i.p. at 0.5 hr in CHEMBL3362937), a narrow 3.3-fold margin.

**Verified ChEMBL Records (11 total; PMID:25014748):**
- `CHEMBL3362929` (`CHEMBL3351514`): Mus musculus (Mus musculus) — MED50 = 30.0 mg kg-1
- `CHEMBL3362933` (`CHEMBL3351514`): Mus musculus (Mus musculus) — MED50 = 100.0 mg kg-1
- `CHEMBL3362935` (`CHEMBL3351514`): Mus musculus (Mus musculus) — MED50 = 300.0 mg kg-1
- `CHEMBL3362932` (`CHEMBL3351514`): Mus musculus (Mus musculus) — MED50 = 300.0 mg kg-1
- `CHEMBL3362937` (`CHEMBL3351514`): Rattus norvegicus (Rattus norvegicus) — MTD = 100.0 mg kg-1
- `CHEMBL3362939` (`CHEMBL3351514`): Rattus norvegicus (Rattus norvegicus) — Activity = 25.0 %
- *(+5 additional ChEMBL activity records verified)*