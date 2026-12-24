<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL94717 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL94717 (`CHEMBL94717`)

**Verdict:** `PK_SAFETY_BLOCK` (selective CNS NMDA NR1A/2B receptor antagonist)

### 1. Clinical, Regulatory & Human PK Status
- **ChEMBL Status:** `pref_name=None`, `max_phase=None`, `oral=False`, mechanisms=0, drug_indications=0
- **ClinicalTrials.gov v2:** 0 registered studies (`NCT` count = 0)
- **OpenFDA Drug Labels:** 0 approved/indexed labels
- **PubChem:** CID 44327626; Formula `C19H23N3`; InChIKey `ZHSYVBJQABBSPQ-UHFFFAOYSA-N`
- **Human PK Parameters:** **0 human PK data** (Cmax = N/A, fu = N/A, %F = N/A, t1/2 = N/A)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 293.41 Da | **ALogP:** 3.11 | **TPSA:** 31.92 A^2
- **HBD / HBA / RotB:** 1 / 2 / 4 | **Lipinski Ro5 violations:** 0 | **QED:** 0.8785
- **PAINS:** 0 alerts | **Brenk:** triple_bond

### 3. Safety & Off-Target Evidence (ChEMBL / Literature)
In ChEMBL document CHEMBL1131994 (Bioorg Med Chem Lett 1999; PMID:10522697; DOI:10.1016/s0960-894x(99)00482-5), CHEMBL94717 potently inhibits rat NR1A/2B NMDA receptors (CHEMBL2096666: IC50 = 74.0 nM, pChEMBL = 7.13), vs NR1A/2A (CHEMBL342: IC50 = 67000.0 nM, pChEMBL = 4.17) and NR1A/2C (CHEMBL401: IC50 > 100000.0 nM), and shows oral in vivo CNS activity in 6-OHDA-lesioned rats (CHEMBL376: MED = 30.0 mg/kg). RDKit flags a Brenk structural alert (triple_bond) and low TPSA (31.92 A^2) consistent with CNS penetration and neurobehavioral toxicity.

**Verified ChEMBL Bioactivities:**
- `CHEMBL342` (Glutamate receptor ionotropic, NMDA 3A / Rattus norvegicus): IC50 = 67000.0 nM (pChEMBL=4.17) [`CHEMBL1131994`]
- `CHEMBL2096666` (Glutamate NMDA receptor; Grin1/Grin2b / Rattus norvegicus): IC50 = 74.0 nM (pChEMBL=7.13) [`CHEMBL1131994`]
- `CHEMBL401` (Glutamate receptor ionotropic, NMDA 2C / Rattus norvegicus): IC50 > 100000.0 nM [`CHEMBL1131994`]
- `CHEMBL376` (Rattus norvegicus / Rattus norvegicus): MED = 30.0 mg kg-1 [`CHEMBL1131994`]

**Verified ChEMBL Source Documents:**
- `CHEMBL1131994` (Bioorg Med Chem Lett 1999, PMID:10522697, DOI:10.1016/s0960-894x(99)00482-5): Discovery of subtype-selective NMDA receptor ligands: 4-benzyl-1-piperidinylalkynylpyrroles, pyrazoles and imidazoles as NR1A/2B antagonists.
