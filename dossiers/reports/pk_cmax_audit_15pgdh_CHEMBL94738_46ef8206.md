<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL94738 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL94738 (`CHEMBL94738`)

**Verdict:** `PK_SAFETY_BLOCK` (triple monoamine reuptake inhibitor (SERT/NET/DAT))

### 1. Clinical, Regulatory & Human PK Status
- **ChEMBL Status:** `pref_name=None`, `max_phase=None`, `oral=False`, mechanisms=0, drug_indications=0
- **ClinicalTrials.gov v2:** 0 registered studies (`NCT` count = 0)
- **OpenFDA Drug Labels:** 0 approved/indexed labels
- **PubChem:** CID 13903153; Formula `C19H18F3N`; InChIKey `GFAORPLVFWRVNE-UHFFFAOYSA-N`
- **Human PK Parameters:** **0 human PK data** (Cmax = N/A, fu = N/A, %F = N/A, t1/2 = N/A)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 317.35 Da | **ALogP:** 4.99 | **TPSA:** 3.24 A^2
- **HBD / HBA / RotB:** 0 / 1 / 1 | **Lipinski Ro5 violations:** 0 | **QED:** 0.7162
- **PAINS:** 0 alerts | **Brenk:** 0 alerts

### 3. Safety & Off-Target Evidence (ChEMBL / Literature)
In ChEMBL document CHEMBL1125119 (J Med Chem 1990; PMID:2213832; DOI:10.1021/jm00172a018), CHEMBL94738 potently inhibits mouse neuronal uptake of serotonin (CHEMBL4642: Ki = 4.8 nM, pChEMBL = 8.32), norepinephrine (CHEMBL2370: Ki = 10.6 nM, pChEMBL = 7.97), and dopamine (CHEMBL2799: Ki = 128.0 nM, pChEMBL = 6.89). It exhibits potent in vivo CNS activity in mice (CHEMBL375: head-twitch antagonism ED50 = 0.55 mg/kg; tetrabenazine ptosis ED50 ~ 2.0 mg/kg i.p.) with ultra-low TPSA (3.24 A^2), conferring severe serotonergic/noradrenergic/CNS off-target risk.

**Verified ChEMBL Bioactivities:**
- `CHEMBL375` (Mus musculus / Mus musculus): ED50 > 3.0 mg.kg-1 [`CHEMBL1125119`]
- `CHEMBL375` (Mus musculus / Mus musculus): ED50 ~ 2.0 mg.kg-1 [`CHEMBL1125119`]
- `CHEMBL2799` (Sodium-dependent dopamine transporter / Mus musculus): Ki = 128.0 nM (pChEMBL=6.89) [`CHEMBL1125119`]
- `CHEMBL2370` (Sodium-dependent noradrenaline transporter / Mus musculus): Ki = 10.6 nM (pChEMBL=7.97) [`CHEMBL1125119`]
- `CHEMBL4642` (Sodium-dependent serotonin transporter / Mus musculus): Ki = 4.8 nM (pChEMBL=8.32) [`CHEMBL1125119`]
- `CHEMBL375` (Mus musculus / Mus musculus): ED50 = 0.55 mg.kg-1 [`CHEMBL1125119`]
- `CHEMBL376` (Rattus norvegicus / Rattus norvegicus): Inhibition = 5.8 % [`CHEMBL1125119`]

**Verified ChEMBL Source Documents:**
- `CHEMBL1125119` (J Med Chem 1990, PMID:2213832, DOI:10.1021/jm00172a018): Pyrroloisoquinoline antidepressants. 3. A focus on serotonin.
