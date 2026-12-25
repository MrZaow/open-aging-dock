<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL97285 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL97285 (`CHEMBL97285`)

**Verdict:** `PK_SAFETY_BLOCK` (potent sigma-1 ligand with MPTP-like tetrahydropyridine)

### 1. Clinical, Regulatory & Human PK Status
- **ChEMBL Status:** `pref_name=None`, `max_phase=None`, `oral=False`, mechanisms=0, drug_indications=0
- **ClinicalTrials.gov v2:** 0 registered studies (`NCT` count = 0)
- **OpenFDA Drug Labels:** 0 approved/indexed labels
- **PubChem:** CID 44327682; Formula `C21H26N2`; InChIKey `MQSPGQTTXPUUKH-UHFFFAOYSA-N`
- **Human PK Parameters:** **0 human PK data** (Cmax = N/A, fu = N/A, %F = N/A, t1/2 = N/A)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 306.45 Da | **ALogP:** 4.5 | **TPSA:** 16.13 A^2
- **HBD / HBA / RotB:** 0 / 2 / 6 | **Lipinski Ro5 violations:** 0 | **QED:** 0.7304
- **PAINS:** 0 alerts | **Brenk:** Aliphatic_long_chain

### 3. Safety & Off-Target Evidence (ChEMBL / Literature)
In ChEMBL document CHEMBL1127185 (Bioorg Med Chem Lett 1993; DOI:10.1016/S0960-894X(01)80892-1; no PubMed ID indexed), CHEMBL97285 exhibits single-digit nanomolar binding to Sigma-1 (CHEMBL287: Ki = 5.86 nM, pChEMBL = 8.23) and sub-micromolar binding to rat D2 dopamine receptor (CHEMBL339: Ki = 957.0 nM, pChEMBL = 6.02). RDKit flags a Brenk alert (Aliphatic_long_chain) with low TPSA (16.13 A^2) and ALogP 4.50, and its 4-(4-methylphenyl)-1,2,3,6-tetrahydropyridine scaffold poses MPTP-like bioactivation/neurotoxicity risk.

**Verified ChEMBL Bioactivities:**
- `CHEMBL287` (Sigma non-opioid intracellular receptor 1 / Homo sapiens): Ki = 5.86 nM (pChEMBL=8.23) [`CHEMBL1127185`]
- `CHEMBL339` (D(2) dopamine receptor / Rattus norvegicus): Ki = 957.0 nM (pChEMBL=6.02) [`CHEMBL1127185`]

**Verified ChEMBL Source Documents:**
- `CHEMBL1127185` (Bioorg Med Chem Lett 1993, PMID:N/A, DOI:10.1016/S0960-894X(01)80892-1): 4-Aryltetrahydropyridines as selective  ligands
