<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL43052 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL43052` (CHEMBL43052)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Development Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Physicochemical & Structural Alert Profile (RDKit)
- **Formula / InChIKey:** `C22H18O3` | `SKCBYKRMSSBHMN-UHFFFAOYSA-N` (PubChem CID: `10246060`)
- **Descriptors:** MW = 330.38 Da, ALogP = 4.97, TPSA = 46.53 A^2, HBD = 1, HBA = 2, RotB = 5, Fsp3 = 0.136
- **Drug-likeness:** Lipinski Ro5 violations = 0 (none), Veber violations = 0, QED = 0.7185
- **Structural Alerts:** None (PAINS: 0, BRENK: 0, NIH: 0, ChEMBL catalogs: 0)

### 2. Live Database & Clinical PK Verification
- **ClinicalTrials.gov v2:** 0 studies | **OpenFDA Drug Labels:** 0 hits | **EuropePMC (`CHEMBL43052`/InChIKey):** 0 hits
- **Human PK Parameters:** 0 human PK records (Cmax: N/A, unbound `fu`: N/A, oral bioavailability `%F`: N/A, t1/2: N/A)
- **Verified Literature:** PMID:7752189

### 3. Pharmacokinetic & Safety Assessment
- **Exposure & ADME Profile**: Ionizable carboxylic acid (`-COOH`) with borderline high lipophilicity (ALogP 4.97) and low TPSA (46.53 A^2). Lipophilic acids characteristically show very high albumin binding (low free fraction `fu`), OATP hepatic uptake, and potential acyl-glucuronidation; unbound systemic exposure at 15-PGDH is uncharacterized.
- **Target/Off-Target Context**: Only 1 ChEMBL bioactivity (`CHEMBL372` *Homo sapiens* TNF-alpha-activated neutrophil adhesion IC50 = 31000.0 nM, pChEMBL 4.51, `CHEMBL1128354`, PMID:7752189). No 15-PGDH, COX-1/2, hERG, or CYP data.
