<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL33702 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL33702` (CHEMBL33702)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Development Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Physicochemical & Structural Alert Profile (RDKit)
- **Formula / InChIKey:** `C21H18N2O2` | `LVXSIERPTSFJBN-UHFFFAOYSA-N` (PubChem CID: `13626860`)
- **Descriptors:** MW = 330.39 Da, ALogP = 4.06, TPSA = 62.12 A^2, HBD = 1, HBA = 3, RotB = 6, Fsp3 = 0.143
- **Drug-likeness:** Lipinski Ro5 violations = 0 (none), Veber violations = 0, QED = 0.6933
- **Structural Alerts:** BRENK: Aliphatic_long_chain; CHEMBL_Dundee: Aliphatic long chain

### 2. Live Database & Clinical PK Verification
- **ClinicalTrials.gov v2:** 0 studies | **OpenFDA Drug Labels:** 0 hits | **EuropePMC (`CHEMBL33702`/InChIKey):** 0 hits
- **Human PK Parameters:** 0 human PK records (Cmax: N/A, unbound `fu`: N/A, oral bioavailability `%F`: N/A, t1/2: N/A)
- **Verified Literature:** PMID:3090264

### 3. Pharmacokinetic & Safety Assessment
- **Exposure & ADME Profile**: Neutral N-(2-cyanoethyl)benzamide (MW 330.39 Da, ALogP 4.06, TPSA 62.12 A^2, Ro5=0, QED 0.6933). Triggers `BRENK: Aliphatic_long_chain` / `CHEMBL_Dundee: Aliphatic long chain` metabolic/flexibility flags and contains an aliphatic nitrile (`N#CCCNC(=O)-`), suggesting CYP oxidative vulnerability; 0 human PK/Cmax/fu/%F.
- **Target/Off-Target Context**: 1 ChEMBL bioactivity (`CHEMBL1123502`, PMID:3090264): *Rattus norvegicus* 5-lipoxygenase (`CHEMBL312`) inhibition < 50.0% at 10 uM. No 15-PGDH, hERG, or human safety data.
