<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL125406 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `nlrp3_CHEMBL125406` (CHEMBL125406)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `nlrp3` | **Development Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Physicochemical & Structural Alert Profile (RDKit)
- **Formula / InChIKey:** `C23H21NO2S` | `UATSKMRSHVFSOE-UHFFFAOYSA-N` (PubChem CID: `10407141`)
- **Descriptors:** MW = 375.49 Da, ALogP = 4.59, TPSA = 37.38 A^2, HBD = 0, HBA = 2, RotB = 2, Fsp3 = 0.217
- **Drug-likeness:** Lipinski Ro5 violations = 0 (none), Veber violations = 0, QED = 0.6569
- **Structural Alerts:** CHEMBL_MLSMR: Hetero_hetero

### 2. Live Database & Clinical PK Verification
- **ClinicalTrials.gov v2:** 0 studies | **OpenFDA Drug Labels:** 0 hits | **EuropePMC (`CHEMBL125406`/InChIKey):** 0 hits
- **Human PK Parameters:** 0 human PK records (Cmax: N/A, unbound `fu`: N/A, oral bioavailability `%F`: N/A, t1/2: N/A)
- **Verified Literature:** PMID:1331449

### 3. Pharmacokinetic & Safety Assessment
- **Exposure & ADME Profile**: Non-ionizable tertiary naphthyl sulfonamide (MW 375.49 Da, ALogP 4.59, TPSA 37.38 A^2, HBD 0, HBA 2, RotB 2, Ro5=0, QED 0.6569); `CHEMBL_MLSMR: Hetero_hetero` reflects only the standard sulfonamide S-N bond (PAINS=0, BRENK=0, NIH=0). High lipophilicity and zero HBD limit aqueous solubility; 0 human PK/Cmax/fu/%F.
- **Target/Off-Target Context**: 1 ChEMBL bioactivity (`CHEMBL1125325`, PMID:1331449): weak *Rattus norvegicus* oxytocin receptor (`CHEMBL3996`) IC50 = 3000.0 nM (pChEMBL 5.52). Zero NLRP3, hERG, or human safety data.
