<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL61304 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: 15pgdh_CHEMBL61304

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Molecule:** `CHEMBL61304` (CID 15729905)

### 1. Clinical & Human PK Status (Live HTTP Verification)
- **ChEMBL Molecule (`CHEMBL61304`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `activities = 4` records.
- **ClinicalTrials.gov v2:** 0 studies found.
- **OpenFDA Drug Label:** HTTP 404 (0 approved labels).
- **Human PK / Exposure:** 0 human PK studies; Cmax = N/A, unbound fraction (fu) = N/A, oral bioavailability (%F) = N/A, t1/2 = N/A.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 382.46 Da | **ALogP:** 4.05 | **TPSA:** 32.26 A2
- **HBD / HBA / RotB:** 0 / 4 / 6
- **Lipinski Ro5 Violations:** 0 | **QED:** 0.6022
- **PAINS:** 0 alerts | **Brenk:** Aliphatic_long_chain

### 3. ChEMBL Bioactivities & Literature Context
CHEMBL61304 (PubChem CID 15729905) is a preclinical 5-fluoro-2-(4-(4-(4-fluoronaphthalen-1-yl)butyl)piperazin-1-yl)pyrimidine from an anti-ischemic/neuroprotective series (doc CHEMBL1127947, Bioorg Med Chem Lett 1994). ChEMBL documents 3 sub-micromolar off-target affinities: human Sigma-1 IC50 = 213.0 nM (pChEMBL 6.67), rat 5-HT1A IC50 = 414.0 nM (6.38), and rat 5-HT2A IC50 = 590.0 nM (6.23), plus 100.0% protection in a rat N2 lethality model. RDKit triggers Brenk 'Aliphatic_long_chain' (butyl linker), with low TPSA (32.26 A2) favoring high BBB penetration and an arylpiperazine basic amine hERG liability. ClinicalTrials.gov = 0, OpenFDA = 404, 0 human PK/Cmax/fu/%F or 15-PGDH/hERG measurements.

### 4. Audit Verdict Rationale
Assigned PK_SAFETY_BLOCK due to multiple potent sub-micromolar CNS GPCR/sigma off-targets (213-590 nM), an RDKit Brenk 'Aliphatic_long_chain' alert, and severe CNS penetration (TPSA 32.26 A2) / arylpiperazine hERG risk in the absence of human PK or 15-PGDH selectivity data.
