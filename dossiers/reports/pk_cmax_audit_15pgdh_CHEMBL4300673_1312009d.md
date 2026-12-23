<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL4300673 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL4300673` (CHEMBL4300673)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Development Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Physicochemical & Structural Alert Profile (RDKit)
- **Formula / InChIKey:** `C24H25NO` | `PHWJALMIXUGHCL-UHFFFAOYSA-N` (PubChem CID: `14280720`)
- **Descriptors:** MW = 343.47 Da, ALogP = 4.98, TPSA = 20.31 A^2, HBD = 0, HBA = 2, RotB = 5, Fsp3 = 0.292
- **Drug-likeness:** Lipinski Ro5 violations = 0 (none), Veber violations = 0, QED = 0.6092
- **Structural Alerts:** CHEMBL_MLSMR: Ketone

### 2. Live Database & Clinical PK Verification
- **ClinicalTrials.gov v2:** 0 studies | **OpenFDA Drug Labels:** 0 hits | **EuropePMC (`CHEMBL4300673`/InChIKey):** 0 hits
- **Human PK Parameters:** 0 human PK records (Cmax: N/A, unbound `fu`: N/A, oral bioavailability `%F`: N/A, t1/2: N/A)
- **Verified Literature:** PMID:39243456, PMID:30223122 (salt CHEMBL4285906)

### 3. Pharmacokinetic & Safety Assessment
- **Safety & Off-Target Block**: Although parent `CHEMBL4300673` lists 1 ChEMBL activity (human AChE `CHEMBL220` IC50 = 9130.0 nM, pChEMBL 5.04, `CHEMBL6127041`, PMID:39243456), its identical HCl salt `CHEMBL4285906` (PubChem CID 14280720, `CHEMBL4265931`, PMID:30223122) carries 23 ChEMBL records showing potent off-target **Sigma-1 receptor Ki = 27.0 nM** (*Cavia porcellus*), **GluN1a/GluN2B NMDA Ki = 139.0 nM**, **Sigma-2 Ki = 802.0 nM**, electric eel AChE IC50 = 9130.0 nM, and human SH-SY5Y cytotoxicity **IC50 = 52000.0 nM (24 h) / 57000.0 nM (48 h)**.
- **PK & hERG Liability**: Lipophilic basic tertiary amine (ALogP 4.98, TPSA 20.31 A^2) plus `CHEMBL_MLSMR: Ketone` alert presents high CNS penetration and unscreened hERG channel block risk; 0 human PK/Cmax/fu/%F.
