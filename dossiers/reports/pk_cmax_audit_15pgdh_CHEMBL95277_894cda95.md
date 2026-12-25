<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL95277 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL95277 (`CHEMBL95277`)

**Verdict:** `PK_SAFETY_BLOCK` (anticonvulsant with narrow therapeutic index and aniline alert)

### 1. Clinical, Regulatory & Human PK Status
- **ChEMBL Status:** `pref_name=None`, `max_phase=None`, `oral=False`, mechanisms=0, drug_indications=0
- **ClinicalTrials.gov v2:** 0 registered studies (`NCT` count = 0)
- **OpenFDA Drug Labels:** 0 approved/indexed labels
- **PubChem:** CID 10716301; Formula `C22H22N4O4`; InChIKey `MGWXKEMNQYTJJB-UHFFFAOYSA-N`
- **Human PK Parameters:** **0 human PK data** (Cmax = N/A, fu = N/A, %F = N/A, t1/2 = N/A)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 406.44 Da | **ALogP:** 3.26 | **TPSA:** 108.47 A^2
- **HBD / HBA / RotB:** 2 / 6 / 2 | **Lipinski Ro5 violations:** 0 | **QED:** 0.6325
- **PAINS:** 0 alerts | **Brenk:** aniline

### 3. Safety & Off-Target Evidence (ChEMBL / Literature)
In ChEMBL document CHEMBL1133456 (J Med Chem 2000; PMID:10956193; DOI:10.1021/jm001002x), CHEMBL95277 shows anticonvulsant activity against audiogenic seizures in DBA/2 mice (CHEMBL612558: tonic ED50 = 26.2 umol/kg, clonic ED50 = 28.4 umol/kg) alongside an explicit in vivo toxic dose (TD50 = 63.8 uM/kg), yielding a Protective index of 2.2 (with measured CLogP = 4.0 and Rm = 0.108, CHEMBL2362975). RDKit additionally flags a Brenk structural alert (aniline). A narrow 2.2x safety margin and primary aromatic amine (aniline) alert block chronic systemic dosing.

**Verified ChEMBL Bioactivities:**
- `CHEMBL612558` (ADMET / None): ED50 = 28.4 umol.kg-1 [`CHEMBL1133456`]
- `CHEMBL612558` (ADMET / None): ED50 = 26.2 umol.kg-1 [`CHEMBL1133456`]
- `CHEMBL612558` (ADMET / None): TD50 = 63.8 uM kg-1 [`CHEMBL1133456`]
- `CHEMBL612558` (ADMET / None): Protective index = 2.2 [`CHEMBL1133456`]
- `CHEMBL2362975` (No relevant target / None): Rm = 0.108 [`CHEMBL1133456`]
- `CHEMBL2362975` (No relevant target / None): CLogP = 4.0 [`CHEMBL1133456`]

**Verified ChEMBL Source Documents:**
- `CHEMBL1133456` (J Med Chem 2000, PMID:10956193, DOI:10.1021/jm001002x): Synthesis and anticonvulsant activity of novel and potent 6,7-methylenedioxyphthalazin-1(2H)-ones.
