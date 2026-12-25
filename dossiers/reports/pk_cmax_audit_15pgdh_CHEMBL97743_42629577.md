<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL97743 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL97743 (`CHEMBL97743`)

**Verdict:** `PK_SAFETY_BLOCK` (functional cysteinyl leukotriene receptor antagonist)

### 1. Clinical, Regulatory & Human PK Status
- **ChEMBL Status:** `pref_name=None`, `max_phase=None`, `oral=False`, mechanisms=0, drug_indications=0
- **ClinicalTrials.gov v2:** 0 registered studies (`NCT` count = 0)
- **OpenFDA Drug Labels:** 0 approved/indexed labels
- **PubChem:** CID 14742700; Formula `C21H21NO3`; InChIKey `GEPCPHZJFQZONY-UHFFFAOYSA-N`
- **Human PK Parameters:** **0 human PK data** (Cmax = N/A, fu = N/A, %F = N/A, t1/2 = N/A)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 335.4 Da | **ALogP:** 4.61 | **TPSA:** 59.42 A^2
- **HBD / HBA / RotB:** 1 / 3 / 8 | **Lipinski Ro5 violations:** 0 | **QED:** 0.6107
- **PAINS:** 0 alerts | **Brenk:** Aliphatic_long_chain

### 3. Safety & Off-Target Evidence (ChEMBL / Literature)
In ChEMBL document CHEMBL1125146 (J Med Chem 1990; PMID:2170649; DOI:10.1021/jm00172a024), CHEMBL97743 binds the cysteinyl leukotriene receptor (CHEMBL2094254: Ki = 110.0 nM, pChEMBL = 6.96) and functionally inhibits leukotriene-induced contractions in guinea pig peripheral lung strips (CHEMBL369: IC50 = 450.0 nM, pChEMBL = 6.35). RDKit also flags a Brenk alert (Aliphatic_long_chain). Sub-micromolar functional CysLT1 blockade represents potent eicosanoid off-target liability.

**Verified ChEMBL Bioactivities:**
- `CHEMBL2094254` (Cysteinyl leukotriene receptor / Homo sapiens): Ki = 110.0 nM (pChEMBL=6.96) [`CHEMBL1125146`]
- `CHEMBL369` (Cavia porcellus / Cavia porcellus): IC50 = 450.0 nM (pChEMBL=6.35) [`CHEMBL1125146`]

**Verified ChEMBL Source Documents:**
- `CHEMBL1125146` (J Med Chem 1990, PMID:2170649, DOI:10.1021/jm00172a024): The development of a novel series of (quinolin-2-ylmethoxy)phenyl-containing compounds as high-affinity leukotriene receptor antagonists. 3. Structural variation of the acidic side chain to give antagonists of enhanced potency.
