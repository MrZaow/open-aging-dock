<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL91315 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL91315 (`CHEMBL91315`)

**Verdict:** `PK_SAFETY_BLOCK` (naphthyl-propionic acid COX-1/COX-2 inhibitor (profen scaffold))

### 1. Clinical, Regulatory & Human PK Status
- **ChEMBL Status:** `pref_name=None`, `max_phase=None`, `oral=False`, mechanisms=0, drug_indications=0
- **ClinicalTrials.gov v2:** 0 registered studies (`NCT` count = 0)
- **OpenFDA Drug Labels:** 0 approved/indexed labels
- **PubChem:** CID 44324205; Formula `C20H17FO2`; InChIKey `KDXOWJPNWSWNAA-UHFFFAOYSA-N`
- **Human PK Parameters:** **0 human PK data** (Cmax = N/A, fu = N/A, %F = N/A, t1/2 = N/A)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 308.35 Da | **ALogP:** 4.76 | **TPSA:** 37.3 A^2
- **HBD / HBA / RotB:** 1 / 1 / 4 | **Lipinski Ro5 violations:** 0 | **QED:** 0.7544
- **PAINS:** 0 alerts | **Brenk:** 0 alerts

### 3. Safety & Off-Target Evidence (ChEMBL / Literature)
In ChEMBL document CHEMBL1133804 (Bioorg Med Chem Lett 2001; PMID:11591502; DOI:10.1016/s0960-894x(01)00534-0), CHEMBL91315 inhibits rat Prostaglandin G/H synthase 1 (CHEMBL4042: IC50 = 2400.0 nM, pChEMBL = 5.62) and Prostaglandin G/H synthase 2 (CHEMBL2977: IC50 = 3500.0 nM, pChEMBL = 5.46), with 16.0% in vivo inhibition in the rat carrageenan paw edema assay at 30 mg/kg (CHEMBL376). Although RDKit triggers 0 PAINS and 0 Brenk alerts, COX-1/COX-2 inhibition directly suppresses PGE2 biosynthesis (counteracting 15-PGDH inhibition) and carries NSAID-class GI and renal toxicity.

**Verified ChEMBL Bioactivities:**
- `CHEMBL2977` (Prostaglandin G/H synthase 2 / Rattus norvegicus): IC50 = 3500.0 nM (pChEMBL=5.46) [`CHEMBL1133804`]
- `CHEMBL4042` (Prostaglandin G/H synthase 1 / Rattus norvegicus): IC50 = 2400.0 nM (pChEMBL=5.62) [`CHEMBL1133804`]
- `CHEMBL376` (Rattus norvegicus / Rattus norvegicus): Inhibition = 16.0 % [`CHEMBL1133804`]

**Verified ChEMBL Source Documents:**
- `CHEMBL1133804` (Bioorg Med Chem Lett 2001, PMID:11591502, DOI:10.1016/s0960-894x(01)00534-0): Naphthalene derivatives: A new series of selective cyclooxygenase-2 inhibitors.
