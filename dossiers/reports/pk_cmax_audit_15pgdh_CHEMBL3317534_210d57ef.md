<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3317534 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL3317534` (CHEMBL3317534)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Development Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Physicochemical & Structural Alert Profile (RDKit)
- **Formula / InChIKey:** `C16H11N3O3` | `JQNPXUDMHRYRAS-UHFFFAOYSA-N` (PubChem CID: `118708194`)
- **Descriptors:** MW = 293.28 Da, ALogP = 2.27, TPSA = 76.3 A^2, HBD = 0, HBA = 5, RotB = 2, Fsp3 = 0.125
- **Drug-likeness:** Lipinski Ro5 violations = 0 (none), Veber violations = 0, QED = 0.6774
- **Structural Alerts:** BRENK: phthalimide; CHEMBL_Dundee: phthalimide

### 2. Live Database & Clinical PK Verification
- **ClinicalTrials.gov v2:** 0 studies | **OpenFDA Drug Labels:** 0 hits | **EuropePMC (`CHEMBL3317534`/InChIKey):** 0 hits
- **Human PK Parameters:** 0 human PK records (Cmax: N/A, unbound `fu`: N/A, oral bioavailability `%F`: N/A, t1/2: N/A)
- **Verified Literature:** PMID:25014748

### 3. Pharmacokinetic & Safety Assessment
- **Safety & Structural Alert Block**: Triggers `BRENK: phthalimide` and `CHEMBL_Dundee: phthalimide` alerts on its N-(pyridin-3-yl)pyrrolidine-2,5-dione cyclic imide core (electrophilic/immunomodulatory cyclic imide liability requiring genotoxicity/teratogenicity exclusion).
- **Target/Off-Target & PK Context**: 6 ChEMBL records (`CHEMBL3351514`, PMID:25014748) cover only qualitative mouse ip anticonvulsant screens (MES/scPTZ at 300 mg/kg) and rat ip rotorod neurotoxicity MTD assays (`assay_type=T`, `CHEMBL3362937`, `CHEMBL3363229`, values unreported). Zero human trials, 0 human PK/Cmax/fu/%F.
