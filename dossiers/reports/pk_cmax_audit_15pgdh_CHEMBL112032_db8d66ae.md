<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL112032 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL112032` (CHEMBL112032)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Development Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Physicochemical & Structural Alert Profile (RDKit)
- **Formula / InChIKey:** `C20H24N2O` | `MUOLSUHKNWPWAP-UHFFFAOYSA-N` (PubChem CID: `14977488`)
- **Descriptors:** MW = 308.42 Da, ALogP = 4.71, TPSA = 41.13 A^2, HBD = 2, HBA = 1, RotB = 4, Fsp3 = 0.35
- **Drug-likeness:** Lipinski Ro5 violations = 0 (none), Veber violations = 0, QED = 0.8435
- **Structural Alerts:** None (PAINS: 0, BRENK: 0, NIH: 0, ChEMBL catalogs: 0)

### 2. Live Database & Clinical PK Verification
- **ClinicalTrials.gov v2:** 0 studies | **OpenFDA Drug Labels:** 0 hits | **EuropePMC (`CHEMBL112032`/InChIKey):** 0 hits
- **Human PK Parameters:** 0 human PK records (Cmax: N/A, unbound `fu`: N/A, oral bioavailability `%F`: N/A, t1/2: N/A)
- **Verified Literature:** PMID:8230120

### 3. Pharmacokinetic & Safety Assessment
- **Exposure & ADME Profile**: Neutral N,N'-disubstituted urea with favorable oral-space descriptors (MW 308.42 Da, TPSA 41.13 A^2, HBD 2, HBA 1, RotB 4, 0 Ro5/Veber violations), though elevated lipophilicity (ALogP 4.71) increases plasma protein binding and CYP oxidative clearance risk.
- **Target/Off-Target Context**: Only 1 ChEMBL bioactivity (`CHEMBL6141` *Oryctolagus cuniculus* ACAT IC50 = 2300.0 nM, pChEMBL 5.64, `CHEMBL1126873`, PMID:8230120). No human 15-PGDH, hERG, CYP, or cytotoxicity data exist.
