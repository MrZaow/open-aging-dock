<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL102322 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL102322` (CHEMBL102322)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Development Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Physicochemical & Structural Alert Profile (RDKit)
- **Formula / InChIKey:** `C25H27N` | `FVMDCJNCPHANNG-UHFFFAOYSA-N` (PubChem CID: `44334317`)
- **Descriptors:** MW = 341.5 Da, ALogP = 5.31, TPSA = 3.24 A^2, HBD = 0, HBA = 1, RotB = 5, Fsp3 = 0.28
- **Drug-likeness:** Lipinski Ro5 violations = 1 (ALogP=5.31>5), Veber violations = 0, QED = 0.6079
- **Structural Alerts:** None (PAINS: 0, BRENK: 0, NIH: 0, ChEMBL catalogs: 0)

### 2. Live Database & Clinical PK Verification
- **ClinicalTrials.gov v2:** 0 studies | **OpenFDA Drug Labels:** 0 hits | **EuropePMC (`CHEMBL102322`/InChIKey):** 0 hits
- **Human PK Parameters:** 0 human PK records (Cmax: N/A, unbound `fu`: N/A, oral bioavailability `%F`: N/A, t1/2: N/A)
- **Verified Literature:** PMID:10447948, PMID:7562917 (isomer CHEMBL127853)

### 3. Pharmacokinetic & Safety Assessment
- **Safety & Off-Target Block**: `CHEMBL102322` binds *Cavia porcellus* histamine H2-PAT/H1 site (`CHEMBL2882`) at **K0.5 = 140.0 nM** (`CHEMBL1132336`, PMID:10447948), and its defined stereoisomer `CHEMBL127853` (`CHEMBL1128562`, PMID:7562917) exhibits potent **rat D(1A) dopamine receptor Ki 0.5 = 54.0 nM**, **Sigma-1 receptor = 150.0 nM**, and **D(2) dopamine receptor = 370.0 nM**.
- **PK & hERG Liability**: Violates Ro5 (`ALogP = 5.31 > 5`) with minimal TPSA (3.24 A^2) and a basic tertiary amine, conferring extreme BBB/CNS penetration, monoaminergic toxicity, and high hERG risk; 0 human PK.
