<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL114155 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL114155` (CHEMBL114155)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Development Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Physicochemical & Structural Alert Profile (RDKit)
- **Formula / InChIKey:** `C23H25N3O` | `ITOPMTGVJBWGKJ-UHFFFAOYSA-N` (PubChem CID: `10760940`)
- **Descriptors:** MW = 359.47 Da, ALogP = 3.59, TPSA = 41.29 A^2, HBD = 1, HBA = 3, RotB = 3, Fsp3 = 0.348
- **Drug-likeness:** Lipinski Ro5 violations = 0 (none), Veber violations = 0, QED = 0.7269
- **Structural Alerts:** BRENK: triple_bond; CHEMBL_Dundee: triple bond

### 2. Live Database & Clinical PK Verification
- **ClinicalTrials.gov v2:** 0 studies | **OpenFDA Drug Labels:** 0 hits | **EuropePMC (`CHEMBL114155`/InChIKey):** 0 hits
- **Human PK Parameters:** 0 human PK records (Cmax: N/A, unbound `fu`: N/A, oral bioavailability `%F`: N/A, t1/2: N/A)
- **Verified Literature:** PMID:10978188, PMID:20692832

### 3. Pharmacokinetic & Safety Assessment
- **Safety & Structural Alert Block**: Triggers `BRENK: triple_bond` and `CHEMBL_Dundee: triple bond` due to the internal propargylamine (`C#CCN`) motif adjacent to a basic 4-benzylpiperidine tertiary amine, carrying mechanism-based CYP/MAO inactivation and metabolic reactivity risks alongside unscreened hERG liability.
- **Target/Off-Target & PK Context**: 5 ChEMBL bioactivities (`CHEMBL1133639`, PMID:10978188; `CHEMBL1221329`, PMID:20692832): weak human NMDA NR1A/2A IC50 = 89000.0 nM, NR1A/2AB IC50 = 62000.0 nM, NR1A/2C > 100000.0 nM, and GRIN1/GRIN2B ratio IC50 = 560.0 / 0.1 vs ifenprodil. Literature notes related 4-benzylpiperidine alkynes lack oral efficacy due to rapid first-pass metabolism (PMID:10978188); 0 human PK.
