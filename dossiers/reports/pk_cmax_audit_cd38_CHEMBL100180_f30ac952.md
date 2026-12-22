<!-- task_key=pk_cmax_audit:cd38_CHEMBL100180 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: cd38_CHEMBL100180

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `cd38` | **Molecule:** `CHEMBL100180` (CID 44331937)

### 1. Clinical & Human PK Status (Live HTTP Verification)
- **ChEMBL Molecule (`CHEMBL100180`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `activities = 1` records.
- **ClinicalTrials.gov v2:** 0 studies found.
- **OpenFDA Drug Label:** HTTP 404 (0 approved labels).
- **Human PK / Exposure:** 0 human PK studies; Cmax = N/A, unbound fraction (fu) = N/A, oral bioavailability (%F) = N/A, t1/2 = N/A.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 330.43 Da | **ALogP:** 3.82 | **TPSA:** 36.36 A2
- **HBD / HBA / RotB:** 1 / 3 / 2
- **Lipinski Ro5 Violations:** 0 | **QED:** 0.7760
- **PAINS:** 0 alerts | **Brenk:** 0 alerts

### 3. ChEMBL Bioactivities & Literature Context
CHEMBL100180 (PubChem CID 44331937) is a preclinical 3-(4-(quinolin-3-yl)phenyl)quinuclidin-3-ol from an orally active squalene synthase (SQS) inhibitor series (PMID:8709131, doc CHEMBL1129249). Its ChEMBL record reports rat microsomal squalene synthase IC50 = 200.0 nM (pChEMBL 6.70), directly targeting host cholesterol/sterol biosynthesis. ClinicalTrials.gov v2 = 0 studies, OpenFDA = 0 labels (404), EuropePMC = 0 hits for CHEMBL100180. Zero human PK, Cmax, fu, %F, CD38 IC50, or hERG data are available, and TPSA is low (36.36 A2) on a basic cationic quinuclidine.

### 4. Audit Verdict Rationale
Assigned PK_SAFETY_BLOCK due to potent 200.0 nM inhibition of mammalian squalene synthase (core host sterol/isoprenoid biosynthesis enzyme with downstream hepatotoxicity/endocrine liabilities in SQS inhibitors), with 0 human PK or CD38 selectivity data.
