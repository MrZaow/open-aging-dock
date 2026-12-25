<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL9612 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL9612 (`CHEMBL9612`)

**Verdict:** `PK_SAFETY_BLOCK` (CNS alpha-2 adrenergic and SERT dual ligand)

### 1. Clinical, Regulatory & Human PK Status
- **ChEMBL Status:** `pref_name=None`, `max_phase=None`, `oral=False`, mechanisms=0, drug_indications=0
- **ClinicalTrials.gov v2:** 0 registered studies (`NCT` count = 0)
- **OpenFDA Drug Labels:** 0 approved/indexed labels
- **PubChem:** CID 10546803; Formula `C23H27NO3`; InChIKey `NXQMDHCUAYGGFA-MSOLQXFVSA-N`
- **Human PK Parameters:** **0 human PK data** (Cmax = N/A, fu = N/A, %F = N/A, t1/2 = N/A)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 365.47 Da | **ALogP:** 4.33 | **TPSA:** 30.93 A^2
- **HBD / HBA / RotB:** 0 / 4 / 5 | **Lipinski Ro5 violations:** 0 | **QED:** 0.789
- **PAINS:** 0 alerts | **Brenk:** 0 alerts

### 3. Safety & Off-Target Evidence (ChEMBL / Literature)
In ChEMBL document CHEMBL1129981 (J Med Chem 1997; PMID:9089327; DOI:10.1021/jm960723m), CHEMBL9612 displaces [3H]rauwolscine at rat cortical alpha-2 adrenergic receptors (CHEMBL2093864: Ki = 113.0 nM, pChEMBL = 6.95) and inhibits [3H]5-HT uptake in rat cortical synaptosomes (CHEMBL313: IC50 = 862.0 nM, pChEMBL = 6.06). Combined with low TPSA (30.93 A^2) and ALogP 4.33, potent central alpha-2 adrenergic and serotonergic engagement creates autonomic, blood pressure, and CNS safety liabilities.

**Verified ChEMBL Bioactivities:**
- `CHEMBL2093864` (Adrenergic receptor alpha-2 / Rattus norvegicus): Ki = 113.0 nM (pChEMBL=6.95) [`CHEMBL1129981`]
- `CHEMBL313` (Sodium-dependent serotonin transporter / Rattus norvegicus): IC50 = 862.0 nM (pChEMBL=6.06) [`CHEMBL1129981`]

**Verified ChEMBL Source Documents:**
- `CHEMBL1129981` (J Med Chem 1997, PMID:9089327, DOI:10.1021/jm960723m): Structure-activity studies for a novel series of N-(arylethyl)-N-(1,2,3,4-tetrahydronaphthalen-1-ylmethyl)-N-methylamine s possessing dual 5-HT uptake inhibiting and alpha2-antagonistic activities.
