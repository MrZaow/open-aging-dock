<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL32740 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: nlrp3_CHEMBL32740 (Target: nlrp3)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Status (Live HTTP Verification)
- **ChEMBL Molecule (`CHEMBL32740`):** `max_phase = None`, `pref_name = None`, PubChem CID `44279329` (Synonyms: CHEMBL32740, BDBM50219529).
- **ClinicalTrials.gov v2:** 0 studies found.
- **OpenFDA Drug Labels:** 0 labels found.
- **EuropePMC:** 0 direct hits for `CHEMBL32740`.
- **Human PK Parameters:** 0 reported human PK studies, `Cmax = N/A`, `fu = N/A`, `%F = N/A`.

### 2. RDKit Physicochemical & Structural Alert Profile
- **InChIKey:** `CBFKPANXJWRIIF-UHFFFAOYSA-N`
- **Descriptors:** MW = `389.46` Da, ALogP = `4.238`, TPSA = `65.64` A^2, HBD = `1`, HBA = `3`, RotB = `2`, Ro5 violations = `0`, QED = `0.713`.
- **Structural Alerts:** PAINS = `0`; BRENK = `0`.

### 3. ChEMBL Bioactivities (1 records)
- Oxytocin receptor (Homo sapiens): Ki = 125.89 nM, pChEMBL 6.90 [CHEMBL1135944 / PMID:11992786] — Ability to displace [3H]oxytocin from human OT receptor (hOT)

### 4. Exposure & Safety Assessment
Potent human Oxytocin receptor binding (Ki = 125.89 nM, pChEMBL 6.90, PMID:11992786) poses an immediate human GPCR off-target safety block before systemic concentrations could reach NLRP3.