<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL97701 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL97701 (`CHEMBL97701`)

**Verdict:** `PK_SAFETY_BLOCK` (potent cysteinyl leukotriene receptor antagonist)

### 1. Clinical, Regulatory & Human PK Status
- **ChEMBL Status:** `pref_name=None`, `max_phase=None`, `oral=False`, mechanisms=0, drug_indications=0
- **ClinicalTrials.gov v2:** 0 registered studies (`NCT` count = 0)
- **OpenFDA Drug Labels:** 0 approved/indexed labels
- **PubChem:** CID 14742738; Formula `C22H21NO3`; InChIKey `JECCWCPVHJLUBI-UHFFFAOYSA-N`
- **Human PK Parameters:** **0 human PK data** (Cmax = N/A, fu = N/A, %F = N/A, t1/2 = N/A)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 347.41 Da | **ALogP:** 4.78 | **TPSA:** 59.42 A^2
- **HBD / HBA / RotB:** 1 / 3 / 5 | **Lipinski Ro5 violations:** 0 | **QED:** 0.7213
- **PAINS:** 0 alerts | **Brenk:** 0 alerts

### 3. Safety & Off-Target Evidence (ChEMBL / Literature)
In ChEMBL document CHEMBL1125146 (J Med Chem 1990; PMID:2170649; DOI:10.1021/jm00172a024), CHEMBL97701 binds the cysteinyl leukotriene (LTD4) receptor in guinea pig lung membranes with high potency (CHEMBL2094254: Ki = 43.0 nM, pChEMBL = 7.37). Potent nanomolar modulation of the eicosanoid/leukotriene cascade introduces major immunological/bronchial off-target pharmacology and direct pathway confounding for 15-PGDH/PGE2 aging interventions.

**Verified ChEMBL Bioactivities:**
- `CHEMBL2094254` (Cysteinyl leukotriene receptor / Homo sapiens): Ki = 43.0 nM (pChEMBL=7.37) [`CHEMBL1125146`]

**Verified ChEMBL Source Documents:**
- `CHEMBL1125146` (J Med Chem 1990, PMID:2170649, DOI:10.1021/jm00172a024): The development of a novel series of (quinolin-2-ylmethoxy)phenyl-containing compounds as high-affinity leukotriene receptor antagonists. 3. Structural variation of the acidic side chain to give antagonists of enhanced potency.
