<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL117669 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL117669` (CHEMBL117669)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Development Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Physicochemical & Structural Alert Profile (RDKit)
- **Formula / InChIKey:** `C20H17F3N2O4` | `LVOGMNHMHJMCPC-AATRIKPKSA-N` (PubChem CID: `44343631`)
- **Descriptors:** MW = 406.36 Da, ALogP = 4.0, TPSA = 77.23 A^2, HBD = 1, HBA = 4, RotB = 6, Fsp3 = 0.2
- **Drug-likeness:** Lipinski Ro5 violations = 0 (none), Veber violations = 0, QED = 0.6713
- **Structural Alerts:** CHEMBL_SureChEMBL: phenylethene

### 2. Live Database & Clinical PK Verification
- **ClinicalTrials.gov v2:** 0 studies | **OpenFDA Drug Labels:** 0 hits | **EuropePMC (`CHEMBL117669`/InChIKey):** 0 hits
- **Human PK Parameters:** 0 human PK records (Cmax: N/A, unbound `fu`: N/A, oral bioavailability `%F`: N/A, t1/2: N/A)
- **Verified Literature:** PMID:15177456

### 3. Pharmacokinetic & Safety Assessment
- **Exposure & ADME Profile**: Acidic `1,2,4-oxadiazolidine-3,5-dione` derivative (MW 406.36 Da, ALogP 4.00, TPSA 77.23 A^2, HBD 1, HBA 4, RotB 6, Ro5=0, QED 0.6713) carrying `CHEMBL_SureChEMBL: phenylethene` (cinnamyl alkene). TZD-like oxadiazolidinedione core warrants PPAR-gamma and N-O ring stability counter-screening; 0 human PK/Cmax/fu/%F.
- **Target/Off-Target Context**: 1 ChEMBL bioactivity (`CHEMBL1147467`, PMID:15177456): `CHEMBL1873` (*Homo sapiens* tissue-type plasminogen activator target tag in PAI-1 assay) IC50 = 5800.0 nM (pChEMBL 5.24). No 15-PGDH, PPAR-gamma, hERG, or human PK data.
