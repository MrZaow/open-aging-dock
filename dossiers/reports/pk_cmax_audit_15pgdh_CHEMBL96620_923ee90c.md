<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL96620 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL96620 (`CHEMBL96620`)

**Verdict:** `PK_SAFETY_BLOCK` (acute in vivo hypotensive agent with labile N,O-acetal)

### 1. Clinical, Regulatory & Human PK Status
- **ChEMBL Status:** `pref_name=None`, `max_phase=None`, `oral=False`, mechanisms=0, drug_indications=0
- **ClinicalTrials.gov v2:** 0 registered studies (`NCT` count = 0)
- **OpenFDA Drug Labels:** 0 approved/indexed labels
- **PubChem:** CID 44327169; Formula `C16H19NO`; InChIKey `GNTKMXBIYZOLFX-UHFFFAOYSA-N`
- **Human PK Parameters:** **0 human PK data** (Cmax = N/A, fu = N/A, %F = N/A, t1/2 = N/A)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 241.33 Da | **ALogP:** 3.66 | **TPSA:** 12.47 A^2
- **HBD / HBA / RotB:** 0 / 2 / 3 | **Lipinski Ro5 violations:** 0 | **QED:** 0.8128
- **PAINS:** 0 alerts | **Brenk:** 0 alerts

### 3. Safety & Off-Target Evidence (ChEMBL / Literature)
In ChEMBL document CHEMBL1137974 (Bioorg Med Chem Lett 2004; PMID:15125935; DOI:10.1016/j.bmcl.2004.03.080), CHEMBL96620 induces dose-dependent acute hypotension in Felis catus (CHEMBL612670) after i.v. dosing: 20.0 mmHg BP decrease (21.0% max effect, 2.0 min duration) at 1 mg/kg and 44.0 mmHg BP decrease (52.0% max effect, 17.0 min duration) at 5 mg/kg. Furthermore, its 2-(piperidin-1-ylmethoxy)naphthalene core is an N,O-acetal aminomethyl ether prone to aqueous hydrolysis releasing formaldehyde, posing acute hemodynamic and chemical-reactivity blocks.

**Verified ChEMBL Bioactivities:**
- `CHEMBL612670` (Felis catus / Felis catus): Decrease in blood pressure = 20.0 mmHg [`CHEMBL1137974`]
- `CHEMBL612670` (Felis catus / Felis catus): Duration = 2.0 min [`CHEMBL1137974`]
- `CHEMBL612670` (Felis catus / Felis catus): Max effect = 21.0 % [`CHEMBL1137974`]
- `CHEMBL612670` (Felis catus / Felis catus): Decrease in blood pressure = 44.0 mmHg [`CHEMBL1137974`]
- `CHEMBL612670` (Felis catus / Felis catus): Duration = 17.0 min [`CHEMBL1137974`]
- `CHEMBL612670` (Felis catus / Felis catus): Max effect = 52.0 % [`CHEMBL1137974`]

**Verified ChEMBL Source Documents:**
- `CHEMBL1137974` (Bioorg Med Chem Lett 2004, PMID:15125935, DOI:10.1016/j.bmcl.2004.03.080): 1- and 2-substituted naphthalenes: a new class of potential hypotensive agents.
