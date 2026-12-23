<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL9220 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL9220` (CHEMBL9220)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Development Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Physicochemical & Structural Alert Profile (RDKit)
- **Formula / InChIKey:** `C18H16N2O` | `GNTPNSNUEOEBES-RMKNXTFCSA-N` (PubChem CID: `44265911`)
- **Descriptors:** MW = 276.34 Da, ALogP = 3.61, TPSA = 44.89 A^2, HBD = 2, HBA = 1, RotB = 4, Fsp3 = 0.056
- **Drug-likeness:** Lipinski Ro5 violations = 0 (none), Veber violations = 0, QED = 0.7509
- **Structural Alerts:** CHEMBL_SureChEMBL: phenylethene

### 2. Live Database & Clinical PK Verification
- **ClinicalTrials.gov v2:** 0 studies | **OpenFDA Drug Labels:** 0 hits | **EuropePMC (`CHEMBL9220`/InChIKey):** 0 hits
- **Human PK Parameters:** 0 human PK records (Cmax: N/A, unbound `fu`: N/A, oral bioavailability `%F`: N/A, t1/2: N/A)
- **Verified Literature:** PMID:1552499

### 3. Pharmacokinetic & Safety Assessment
- **Safety & Off-Target Block**: 1 ChEMBL bioactivity (`CHEMBL1125403`, PMID:1552499) reveals potent sub-200 nM off-target antagonism at *Rattus norvegicus* **Cholecystokinin receptor type A (CCK-A, `CHEMBL2871`) Ki = 180.0 nM** (pChEMBL 6.75), directly implicating gallbladder/pancreatic/GI motility off-target physiology, alongside `CHEMBL_SureChEMBL: phenylethene` (cinnamyl alkene CYP epoxidation motif).
- **PK Context**: Low-MW neutral indole-2-carboxamide (MW 276.34 Da, ALogP 3.61, TPSA 44.89 A^2, Ro5=0) with zero human CCK-A selectivity, hERG, CYP, or PK/Cmax/fu/%F data.
