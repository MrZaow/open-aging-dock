<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL9112 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL9112 (`CHEMBL9112`)

**Verdict:** `PK_SAFETY_BLOCK` (ketorolac-class pyrrolizine carboxylic acid NSAID)

### 1. Clinical, Regulatory & Human PK Status
- **ChEMBL Status:** `pref_name=None`, `max_phase=None`, `oral=False`, mechanisms=0, drug_indications=0
- **ClinicalTrials.gov v2:** 0 registered studies (`NCT` count = 0)
- **OpenFDA Drug Labels:** 0 approved/indexed labels
- **PubChem:** CID 13487059; Formula `C16H12F3NO3`; InChIKey `ALTJSFCEWJIFBW-UHFFFAOYSA-N`
- **Human PK Parameters:** **0 human PK data** (Cmax = N/A, fu = N/A, %F = N/A, t1/2 = N/A)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 323.27 Da | **ALogP:** 3.31 | **TPSA:** 59.3 A^2
- **HBD / HBA / RotB:** 1 / 2 / 3 | **Lipinski Ro5 violations:** 0 | **QED:** 0.8817
- **PAINS:** 0 alerts | **Brenk:** 0 alerts

### 3. Safety & Off-Target Evidence (ChEMBL / Literature)
In ChEMBL document CHEMBL1123117 (J Med Chem 1985; PMID:4020827; DOI:10.1021/jm00146a011), CHEMBL9112 demonstrates potent in vivo anti-inflammatory activity in the carrageenan rat paw edema assay (Rattus norvegicus CHEMBL376: Activity <= 1.0) and analgesic activity in the mouse phenylquinone writhing assay (Mus musculus CHEMBL375: Activity < 10.0), with measured HPLC LogP = 3.69 (CHEMBL2362975). As a 5-aroyl-1,2-dihydro-3H-pyrrolo[1,2-a]pyrrole-1-carboxylic acid (ketorolac-class COX NSAID scaffold), it carries gastrointestinal mucosal, renal hemodynamic, and PGE2-suppression liabilities that directly oppose 15-PGDH inhibition in chronic aging prevention.

**Verified ChEMBL Bioactivities:**
- `CHEMBL376` (Rattus norvegicus / Rattus norvegicus): Activity <= 1.0 [`CHEMBL1123117`]
- `CHEMBL375` (Mus musculus / Mus musculus): Activity < 10.0 [`CHEMBL1123117`]
- `CHEMBL2362975` (No relevant target / None): LogP = 3.69 [`CHEMBL1123117`]

**Verified ChEMBL Source Documents:**
- `CHEMBL1123117` (J Med Chem 1985, PMID:4020827, DOI:10.1021/jm00146a011): Synthesis and antiinflammatory and analgesic activity of 5-aroyl-1,2-dihydro-3H-pyrrolo[1,2-a]pyrrole-1-carboxylic acids and related compounds.
