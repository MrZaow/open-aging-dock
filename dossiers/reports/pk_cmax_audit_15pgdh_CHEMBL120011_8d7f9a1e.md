<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL120011 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL120011` (CHEMBL120011)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Development Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Physicochemical & Structural Alert Profile (RDKit)
- **Formula / InChIKey:** `C24H25N3` | `CKTRIARPBUMFAC-UHFFFAOYSA-N` (PubChem CID: `19820508`)
- **Descriptors:** MW = 355.49 Da, ALogP = 4.46, TPSA = 36.42 A^2, HBD = 2, HBA = 3, RotB = 5, Fsp3 = 0.208
- **Drug-likeness:** Lipinski Ro5 violations = 0 (none), Veber violations = 0, QED = 0.7089
- **Structural Alerts:** None (PAINS: 0, BRENK: 0, NIH: 0, ChEMBL catalogs: 0)

### 2. Live Database & Clinical PK Verification
- **ClinicalTrials.gov v2:** 0 studies | **OpenFDA Drug Labels:** 0 hits | **EuropePMC (`CHEMBL120011`/InChIKey):** 0 hits
- **Human PK Parameters:** 0 human PK records (Cmax: N/A, unbound `fu`: N/A, oral bioavailability `%F`: N/A, t1/2: N/A)
- **Verified Literature:** None

### 3. Pharmacokinetic & Safety Assessment
- **Safety & Off-Target Block**: Potent nanomolar functional off-target pharmacology in ChEMBL (`CHEMBL1159134`, Bioorg Med Chem Lett 1994): **Kd = 50.12 nM** (pChEMBL 7.30, `CHEMBL612545`) for calcium channel-blocking activity in K+-depolarized guinea pig ileum strips, alongside rat heart L-type Ca2+ channel `[3H]nitrendipine` IC50 > 1000.0 nM (`CHEMBL3762`).
- **PK & Cardiovascular Risk**: Basic cyclic guanidine/benzodiazepine-like amine with low TPSA (36.42 A^2) and ALogP 4.46 presents uncharacterized cardiovascular/smooth-muscle ion-channel and hERG liabilities; 0 human trials and 0 human PK/Cmax/fu/%F.
