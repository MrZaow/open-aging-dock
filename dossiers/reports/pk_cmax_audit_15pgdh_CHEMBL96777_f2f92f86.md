<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL96777 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL96777 (`CHEMBL96777`)

**Verdict:** `PK_SAFETY_BLOCK` (potent sigma-1/D2 ligand with MPTP-class tetrahydropyridine)

### 1. Clinical, Regulatory & Human PK Status
- **ChEMBL Status:** `pref_name=None`, `max_phase=None`, `oral=False`, mechanisms=0, drug_indications=0
- **ClinicalTrials.gov v2:** 0 registered studies (`NCT` count = 0)
- **OpenFDA Drug Labels:** 0 approved/indexed labels
- **PubChem:** CID 15166841; Formula `C20H24N2`; InChIKey `JHVGMVBCFXYAFS-UHFFFAOYSA-N`
- **Human PK Parameters:** **0 human PK data** (Cmax = N/A, fu = N/A, %F = N/A, t1/2 = N/A)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 292.43 Da | **ALogP:** 4.19 | **TPSA:** 16.13 A^2
- **HBD / HBA / RotB:** 0 / 2 / 6 | **Lipinski Ro5 violations:** 0 | **QED:** 0.742
- **PAINS:** 0 alerts | **Brenk:** Aliphatic_long_chain

### 3. Safety & Off-Target Evidence (ChEMBL / Literature)
In ChEMBL document CHEMBL1127185 (Bioorg Med Chem Lett 1993; DOI:10.1016/S0960-894X(01)80892-1; no PubMed ID indexed), CHEMBL96777 shows potent affinity for Sigma-1 (CHEMBL287: Ki = 2.72 nM, pChEMBL = 8.56) and rat D2 dopamine receptor (CHEMBL339: Ki = 69.1 nM, pChEMBL = 7.16), plus potent in vivo CNS neuroleptic/dopaminergic suppression: mouse locomotor inhibition (CHEMBL375: ED50 = 0.6 mg/kg i.p.), 87.0% inhibition of rat dopamine synthesis (10 mg/kg i.p.), and 80.0% inhibition of dopamine firing (2.5 mg/kg i.p., CHEMBL376). It also carries a Brenk Aliphatic_long_chain alert and the 4-phenyl-1,2,3,6-tetrahydropyridine MPTP neurotoxicophore.

**Verified ChEMBL Bioactivities:**
- `CHEMBL287` (Sigma non-opioid intracellular receptor 1 / Homo sapiens): Ki = 2.72 nM (pChEMBL=8.56) [`CHEMBL1127185`]
- `CHEMBL339` (D(2) dopamine receptor / Rattus norvegicus): Ki = 69.1 nM (pChEMBL=7.16) [`CHEMBL1127185`]
- `CHEMBL375` (Mus musculus / Mus musculus): ED50 = 0.6 mg.kg-1 [`CHEMBL1127185`]
- `CHEMBL376` (Rattus norvegicus / Rattus norvegicus): Inhibition = 87.0 % [`CHEMBL1127185`]
- `CHEMBL376` (Rattus norvegicus / Rattus norvegicus): Inhibition = 80.0 % [`CHEMBL1127185`]

**Verified ChEMBL Source Documents:**
- `CHEMBL1127185` (Bioorg Med Chem Lett 1993, PMID:N/A, DOI:10.1016/S0960-894X(01)80892-1): 4-Aryltetrahydropyridines as selective  ligands
