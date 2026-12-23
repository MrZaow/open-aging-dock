<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL96126 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL96126` (CHEMBL96126)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Development Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Physicochemical & Structural Alert Profile (RDKit)
- **Formula / InChIKey:** `C18H15F2N3O` | `KXAFRLWUTJJTAF-UHFFFAOYSA-N` (PubChem CID: `33950497`)
- **Descriptors:** MW = 327.33 Da, ALogP = 3.39, TPSA = 46.92 A^2, HBD = 1, HBA = 2, RotB = 4, Fsp3 = 0.111
- **Drug-likeness:** Lipinski Ro5 violations = 0 (none), Veber violations = 0, QED = 0.7983
- **Structural Alerts:** None (PAINS: 0, BRENK: 0, NIH: 0, ChEMBL catalogs: 0)

### 2. Live Database & Clinical PK Verification
- **ClinicalTrials.gov v2:** 0 studies | **OpenFDA Drug Labels:** 0 hits | **EuropePMC (`CHEMBL96126`/InChIKey):** 0 hits
- **Human PK Parameters:** 0 human PK records (Cmax: N/A, unbound `fu`: N/A, oral bioavailability `%F`: N/A, t1/2: N/A)
- **Verified Literature:** PMID:9873623

### 3. Pharmacokinetic & Safety Assessment
- **Exposure & ADME Profile**: Neutral bis-fluorophenyl pyrazole carboxamide with balanced physicochemical descriptors (MW 327.33 Da, ALogP 3.39, TPSA 46.92 A^2, HBD 1, HBA 2, RotB 4, 0 Ro5/Veber violations, QED 0.7983), but zero measured human PK, solubility, microsomal stability, Cmax, `fu`, or `%F`.
- **Target/Off-Target Context**: 2 ChEMBL bioactivities (`CHEMBL1130610`, PMID:9873623): *Rattus norvegicus* MLR immunosuppressant IC50 = 330.0 nM (pChEMBL 6.48), but inactive in *Homo sapiens* HMLR (<20.0% inhibition at 10 uM). No 15-PGDH, hERG, or CYP data.
