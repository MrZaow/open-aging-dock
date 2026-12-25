<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL94811 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL94811 (`CHEMBL94811`)

**Verdict:** `PK_SAFETY_BLOCK` (potent dopamine D2/D3 and 5-HT1A CNS ligand)

### 1. Clinical, Regulatory & Human PK Status
- **ChEMBL Status:** `pref_name=None`, `max_phase=None`, `oral=False`, mechanisms=0, drug_indications=0
- **ClinicalTrials.gov v2:** 0 registered studies (`NCT` count = 0)
- **OpenFDA Drug Labels:** 0 approved/indexed labels
- **PubChem:** CID 10086395; Formula `C21H24N2`; InChIKey `JSFVESKREDQPEC-OAQYLSRUSA-N`
- **Human PK Parameters:** **0 human PK data** (Cmax = N/A, fu = N/A, %F = N/A, t1/2 = N/A)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 304.44 Da | **ALogP:** 4.37 | **TPSA:** 27.03 A^2
- **HBD / HBA / RotB:** 0 / 2 / 5 | **Lipinski Ro5 violations:** 0 | **QED:** 0.8198
- **PAINS:** 0 alerts | **Brenk:** 0 alerts

### 3. Safety & Off-Target Evidence (ChEMBL / Literature)
In ChEMBL document CHEMBL1127438 (J Med Chem 1994; PMID:8064801; DOI:10.1021/jm00043a013), CHEMBL94811 binds human D2 autoreceptors (CHEMBL217: Ki = 29.0 nM, pChEMBL = 7.54; also Ki = 60.0 nM, pChEMBL = 7.22), rat striatal D2 (CHEMBL339: Ki = 80.0 nM, pChEMBL = 7.10), human D3 (CHEMBL234: Ki = 36.0 nM, pChEMBL = 7.44), and rat 5-HT1A (CHEMBL273: Ki = 180.0 nM, pChEMBL = 6.75), while increasing rat striatal DOPAC (280.0%) and locomotor activity (484.0%) at 100 umol/kg s.c. (CHEMBL376). Low TPSA (27.03 A^2) and nM D2/D3 blockade create unacceptable neuroleptic/extrapyramidal risks.

**Verified ChEMBL Bioactivities:**
- `CHEMBL339` (D(2) dopamine receptor / Rattus norvegicus): Ki = 80.0 nM (pChEMBL=7.10) [`CHEMBL1127438`]
- `CHEMBL217` (D(2) dopamine receptor / Homo sapiens): Ki = 60.0 nM (pChEMBL=7.22) [`CHEMBL1127438`]
- `CHEMBL217` (D(2) dopamine receptor / Homo sapiens): Ki = 29.0 nM (pChEMBL=7.54) [`CHEMBL1127438`]
- `CHEMBL234` (D(3) dopamine receptor / Homo sapiens): Ki = 36.0 nM (pChEMBL=7.44) [`CHEMBL1127438`]
- `CHEMBL273` (5-hydroxytryptamine receptor 1A / Rattus norvegicus): Ki = 180.0 nM (pChEMBL=6.75) [`CHEMBL1127438`]
- `CHEMBL376` (Rattus norvegicus / Rattus norvegicus): Activity = 280.0 % [`CHEMBL1127438`]
- `CHEMBL376` (Rattus norvegicus / Rattus norvegicus): Control = 484.0 % [`CHEMBL1127438`]

**Verified ChEMBL Source Documents:**
- `CHEMBL1127438` (J Med Chem 1994, PMID:8064801, DOI:10.1021/jm00043a013): Substituted (S)-phenylpiperidines and rigid congeners as preferential dopamine autoreceptor antagonists: synthesis and structure-activity relationships.
