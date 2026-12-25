<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3317530 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL3317530 (`CHEMBL3317530`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Clinical & Human PK Coverage (Live API Verification)
- **ClinicalTrials.gov v2:** 0 studies (`query.term` for `CHEMBL3317530` / synonyms).
- **OpenFDA Drug Labels:** 0 records (HTTP 404 for `CHEMBL3317530`).
- **EuropePMC (PK/Clinical):** 0 hits (`hitCount: 0`); **ChEMBL Mechanisms/Indications:** 0 / 0.
- **Human PK Parameters:** Cmax = N/A (0 human data), fu = N/A, %F = N/A.

### 2. Physicochemical & RDKit Structural Alert Profile
- **PubChem CID:** `118708190` | **InChIKey:** `YDONWMSHUXSQCE-UHFFFAOYSA-N`
- **RDKit Descriptors:** MW = 326.74 Da, ALogP = 3.53, TPSA = 63.41 A^2, HBD = 0, HBA = 4, RotB = 2, Ro5 violations = 0, QED = 0.6758
- **Structural Alerts:** PAINS = []; Brenk = ['phthalimide']; Extended = BRENK: phthalimide; CHEMBL_Dundee: phthalimide

### 3. Safety Block Basis & ChEMBL Bioactivities
CHEMBL3317530 (PubChem CID 118708190) triggers BRENK `phthalimide` and CHEMBL_Dundee `phthalimide` alerts and exhibits in vivo CNS anticonvulsant activity in mice (MED50 = 300.0 mg kg-1 i.p. at 0.5 hr in MES CHEMBL3362929 and scPTZ CHEMBL3362935; doc CHEMBL3351514, PMID:25014748). Rat rotorod neurotoxicity (CHEMBL3362937, CHEMBL3363229) is annotated `Not Determined`, while the parent N-phenyl-succinimide congener in the same study (PMID:25014748) causes rotorod neurotoxicity at 100 mg/kg.

**Verified ChEMBL Records (6 total; PMID:25014748):**
- `CHEMBL3362929` (`CHEMBL3351514`): Mus musculus (Mus musculus) — MED50 = 300.0 mg kg-1
- `CHEMBL3362934` (`CHEMBL3351514`): Mus musculus (Mus musculus) — Activity: NR
- `CHEMBL3362935` (`CHEMBL3351514`): Mus musculus (Mus musculus) — MED50 = 300.0 mg kg-1
- `CHEMBL3362931` (`CHEMBL3351514`): Mus musculus (Mus musculus) — Activity: NR
- `CHEMBL3362937` (`CHEMBL3351514`): Rattus norvegicus (Rattus norvegicus) — MTD: Not Determined
- `CHEMBL3363229` (`CHEMBL3351514`): Rattus norvegicus (Rattus norvegicus) — MTD: Not Determined