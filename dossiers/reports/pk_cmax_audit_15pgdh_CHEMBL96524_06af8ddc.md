<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL96524 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL96524 (`CHEMBL96524`)

**Verdict:** `PK_SAFETY_BLOCK` (potent sigma-1 ligand with MPTP-like tetrahydropyridine alert)

### 1. Clinical, Regulatory & Human PK Status
- **ChEMBL Status:** `pref_name=None`, `max_phase=None`, `oral=False`, mechanisms=0, drug_indications=0
- **ClinicalTrials.gov v2:** 0 registered studies (`NCT` count = 0)
- **OpenFDA Drug Labels:** 0 approved/indexed labels
- **PubChem:** CID 15166844; Formula `C22H25N3`; InChIKey `WOVOLFXUPUQCAS-UHFFFAOYSA-N`
- **Human PK Parameters:** **0 human PK data** (Cmax = N/A, fu = N/A, %F = N/A, t1/2 = N/A)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 331.46 Da | **ALogP:** 4.67 | **TPSA:** 31.92 A^2
- **HBD / HBA / RotB:** 1 / 2 / 6 | **Lipinski Ro5 violations:** 0 | **QED:** 0.6654
- **PAINS:** 0 alerts | **Brenk:** Aliphatic_long_chain

### 3. Safety & Off-Target Evidence (ChEMBL / Literature)
In ChEMBL document CHEMBL1127185 (Bioorg Med Chem Lett 1993; DOI:10.1016/S0960-894X(01)80892-1; no PubMed ID indexed), CHEMBL96524 binds human Sigma-1 receptor (CHEMBL287: Ki = 10.3 nM, pChEMBL = 7.99; guinea pig brain [3H]3-PPP assay) and rat D2 dopamine receptor (CHEMBL339: Ki = 286.0 nM, pChEMBL = 6.54). RDKit flags a Brenk alert (Aliphatic_long_chain), and the 4-(indol-3-yl)-1,2,3,6-tetrahydropyridine substructure represents an oxidizable MPTP-like neurotoxicophore alongside nM sigma-1/D2 CNS off-target affinity.

**Verified ChEMBL Bioactivities:**
- `CHEMBL287` (Sigma non-opioid intracellular receptor 1 / Homo sapiens): Ki = 10.3 nM (pChEMBL=7.99) [`CHEMBL1127185`]
- `CHEMBL339` (D(2) dopamine receptor / Rattus norvegicus): Ki = 286.0 nM (pChEMBL=6.54) [`CHEMBL1127185`]

**Verified ChEMBL Source Documents:**
- `CHEMBL1127185` (Bioorg Med Chem Lett 1993, PMID:N/A, DOI:10.1016/S0960-894X(01)80892-1): 4-Aryltetrahydropyridines as selective  ligands
