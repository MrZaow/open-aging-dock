<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL48575 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL48575` (CHEMBL48575)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Development Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Physicochemical & Structural Alert Profile (RDKit)
- **Formula / InChIKey:** `C23H20N2O3` | `HUAIQRGCPXVBHD-UHFFFAOYSA-N` (PubChem CID: `10270611`)
- **Descriptors:** MW = 372.42 Da, ALogP = 3.98, TPSA = 58.64 A^2, HBD = 1, HBA = 4, RotB = 4, Fsp3 = 0.13
- **Drug-likeness:** Lipinski Ro5 violations = 0 (none), Veber violations = 0, QED = 0.704
- **Structural Alerts:** CHEMBL_Inpharmatica: Filter20_hydrazine; CHEMBL_LINT: carbamate include di-substitued N; CHEMBL_MLSMR: Ketone, Hetero_hetero; CHEMBL_SureChEMBL: Phenylester

### 2. Live Database & Clinical PK Verification
- **ClinicalTrials.gov v2:** 0 studies | **OpenFDA Drug Labels:** 0 hits | **EuropePMC (`CHEMBL48575`/InChIKey):** 0 hits
- **Human PK Parameters:** 0 human PK records (Cmax: N/A, unbound `fu`: N/A, oral bioavailability `%F`: N/A, t1/2: N/A)
- **Verified Literature:** PMID:15026062

### 3. Pharmacokinetic & Safety Assessment
- **Safety & Reactive Alert Block**: Carries 4 ChEMBL structural/reactive alerts (`CHEMBL_Inpharmatica: Filter20_hydrazine`, `CHEMBL_SureChEMBL: Phenylester`, `CHEMBL_MLSMR: Ketone, Hetero_hetero`, `CHEMBL_LINT: carbamate include di-substitued N`). Chemically an activated phenolic aryl carbazate (`Ar-O-C(=O)-NH-N<`) from a covalent serine-hydrolase hormone-sensitive lipase (HSL) inhibitor series (`CHEMBL1137968`, PMID:15026062), conferring irreversible acylating reactivity, plasma esterase lability, and hydrazine N-N toxicity risk.
- **Target/Off-Target & PK Context**: 2 ChEMBL records show 21.0% human HSL (`CHEMBL3590`) inhibition (IC50 not tested); 0 human PK/Cmax/fu/%F.
