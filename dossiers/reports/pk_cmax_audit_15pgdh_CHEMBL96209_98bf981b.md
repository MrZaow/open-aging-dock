<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL96209 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL96209` (CHEMBL96209)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Development Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Physicochemical & Structural Alert Profile (RDKit)
- **Formula / InChIKey:** `C19H17F2N3O` | `LDPDUDDRHYVPKW-UHFFFAOYSA-N` (PubChem CID: `33948385`)
- **Descriptors:** MW = 341.36 Da, ALogP = 3.43, TPSA = 46.92 A^2, HBD = 1, HBA = 2, RotB = 5, Fsp3 = 0.158
- **Drug-likeness:** Lipinski Ro5 violations = 0 (none), Veber violations = 0, QED = 0.7728
- **Structural Alerts:** None (PAINS: 0, BRENK: 0, NIH: 0, ChEMBL catalogs: 0)

### 2. Live Database & Clinical PK Verification
- **ClinicalTrials.gov v2:** 0 studies | **OpenFDA Drug Labels:** 0 hits | **EuropePMC (`CHEMBL96209`/InChIKey):** 0 hits
- **Human PK Parameters:** 0 human PK records (Cmax: N/A, unbound `fu`: N/A, oral bioavailability `%F`: N/A, t1/2: N/A)
- **Verified Literature:** PMID:9873623

### 3. Pharmacokinetic & Safety Assessment
- **Exposure & ADME Profile**: Phenethyl homolog of `CHEMBL96126` with clean Ro5/Veber profile (MW 341.36 Da, ALogP 3.43, TPSA 46.92 A^2, HBD 1, HBA 2, RotB 5, QED 0.7728) and zero structural alerts, but zero human PK, Cmax, `fu`, `%F`, or metabolic stability data.
- **Target/Off-Target Context**: 2 ChEMBL bioactivities (`CHEMBL1130610`, PMID:9873623): *Rattus norvegicus* MLR immunosuppressant IC50 = 300.0 nM (pChEMBL 6.52), while inactive in *Homo sapiens* HMLR (<20.0% inhibition at 10 uM). No 15-PGDH, hERG, or CYP data.
