<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL97979 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL97979` (CHEMBL97979)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Development Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Physicochemical & Structural Alert Profile (RDKit)
- **Formula / InChIKey:** `C27H34N2O` | `KVNPCTLYRRUZDP-UHFFFAOYSA-N` (PubChem CID: `11327115`)
- **Descriptors:** MW = 402.58 Da, ALogP = 5.85, TPSA = 23.55 A^2, HBD = 0, HBA = 2, RotB = 4, Fsp3 = 0.519
- **Drug-likeness:** Lipinski Ro5 violations = 1 (ALogP=5.85>5), Veber violations = 0, QED = 0.6404
- **Structural Alerts:** None (PAINS: 0, BRENK: 0, NIH: 0, ChEMBL catalogs: 0)

### 2. Live Database & Clinical PK Verification
- **ClinicalTrials.gov v2:** 0 studies | **OpenFDA Drug Labels:** 0 hits | **EuropePMC (`CHEMBL97979`/InChIKey):** 0 hits
- **Human PK Parameters:** 0 human PK records (Cmax: N/A, unbound `fu`: N/A, oral bioavailability `%F`: N/A, t1/2: N/A)
- **Verified Literature:** PMID:15163178, PMID:20979364

### 3. Pharmacokinetic & Safety Assessment
- **Safety & Off-Target Block**: 7 ChEMBL bioactivities (`CHEMBL1148282`, PMID:15163178; `CHEMBL1275396`, PMID:20979364) establish potent human GPCR off-targets: **Mu-type opioid receptor (`CHEMBL233`) Ki = 210.0 nM** (pChEMBL 6.68), **Nociceptin receptor (`CHEMBL2014`) Ki = 253.0 nM** (pChEMBL 6.60; `[35S]GTP-gamma-S` EC50 > 10000.0 nM), **Kappa-type opioid (`CHEMBL237`) Ki = 3869.0 nM**, and rat alpha3beta4/alpha4beta2 nAChR Ki = 10000.0 nM.
- **PK & hERG Liability**: Violates Lipinski Ro5 (`ALogP = 5.85 > 5`) with very low TPSA (23.55 A^2) and a basic tertiary piperidine amine, creating high CNS opioid/NOP penetration and classic hERG channel blockade risk; 0 human PK.
