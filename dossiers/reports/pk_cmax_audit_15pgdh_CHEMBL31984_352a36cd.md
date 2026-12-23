<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL31984 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL31984` (CHEMBL31984)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Development Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Physicochemical & Structural Alert Profile (RDKit)
- **Formula / InChIKey:** `C22H21NO2` | `ACIRYVXBTYLTSG-UHFFFAOYSA-N` (PubChem CID: `13079671`)
- **Descriptors:** MW = 331.42 Da, ALogP = 5.14, TPSA = 38.33 A^2, HBD = 1, HBA = 3, RotB = 6, Fsp3 = 0.136
- **Drug-likeness:** Lipinski Ro5 violations = 1 (ALogP=5.14>5), Veber violations = 0, QED = 0.6354
- **Structural Alerts:** CHEMBL_MLSMR: Ester

### 2. Live Database & Clinical PK Verification
- **ClinicalTrials.gov v2:** 0 studies | **OpenFDA Drug Labels:** 0 hits | **EuropePMC (`CHEMBL31984`/InChIKey):** 0 hits
- **Human PK Parameters:** 0 human PK records (Cmax: N/A, unbound `fu`: N/A, oral bioavailability `%F`: N/A, t1/2: N/A)
- **Verified Literature:** PMID:6604816

### 3. Pharmacokinetic & Safety Assessment
- **Exposure & ADME Profile**: Carries 1 Lipinski Ro5 violation (`ALogP = 5.14 > 5`) and `CHEMBL_MLSMR: Ester` (labile ethyl benzoate ester + secondary aniline). Rapid plasma/hepatic esterase hydrolysis of the ethyl ester to the carboxylate and poor aqueous solubility are expected to severely limit systemic parent exposure; 0 human PK, Cmax, `fu`, or `%F`.
- **Target/Off-Target Context**: 7 ChEMBL records (`CHEMBL1122501`, PMID:6604816, CAS 61439-48-3): in vitro rat ACAT (`CHEMBL285`) inhibition = 19.0%, and rat diet dosing (0.025-0.10% diet) gave serum sterol 94-102% and triglycerides 52-76% of control. No human safety or hERG data.
