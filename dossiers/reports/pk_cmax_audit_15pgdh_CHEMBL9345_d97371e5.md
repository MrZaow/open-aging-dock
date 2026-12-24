<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL9345 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL9345 (`CHEMBL9345`)

**Verdict:** `PK_SAFETY_BLOCK` (2-(phenylamino)imidazoline prostacyclin/adrenergic-class ligand)

### 1. Clinical, Regulatory & Human PK Status
- **ChEMBL Status:** `pref_name=None`, `max_phase=None`, `oral=False`, mechanisms=0, drug_indications=0
- **ClinicalTrials.gov v2:** 0 registered studies (`NCT` count = 0)
- **OpenFDA Drug Labels:** 0 approved/indexed labels
- **PubChem:** CID 21876736; Formula `C18H18F3N3O`; InChIKey `QOLXEDKLRDCBNU-UHFFFAOYSA-N`
- **Human PK Parameters:** **0 human PK data** (Cmax = N/A, fu = N/A, %F = N/A, t1/2 = N/A)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 349.36 Da | **ALogP:** 3.59 | **TPSA:** 45.65 A^2
- **HBD / HBA / RotB:** 2 / 4 / 5 | **Lipinski Ro5 violations:** 0 | **QED:** 0.8672
- **PAINS:** 0 alerts | **Brenk:** 0 alerts

### 3. Safety & Off-Target Evidence (ChEMBL / Literature)
In ChEMBL document CHEMBL1146672 (Bioorg Med Chem Lett 2004; PMID:15013022; DOI:10.1016/j.bmcl.2003.10.070), CHEMBL9345 (a 2-(phenylamino)imidazoline derivative) displays potent functional antagonism of carbaprostacyclin-stimulated cAMP accumulation in human SH-SY5Y neuroblastoma cells (CHEMBL614910: pKB = 8.7, corresponding to ~2.0 nM). Prostacyclin receptor antagonism and phenylaminoimidazoline adrenergic/imidazoline cross-reactivity pose severe autonomic, platelet, and vascular homeostasis liabilities unsuitable for chronic exposure.

**Verified ChEMBL Bioactivities:**
- `CHEMBL614910` (SH-SY5Y / Homo sapiens): pKB = 8.7 [`CHEMBL1146672`]

**Verified ChEMBL Source Documents:**
- `CHEMBL1146672` (Bioorg Med Chem Lett 2004, PMID:15013022, DOI:10.1016/j.bmcl.2003.10.070): Discovery and SAR development of 2-(phenylamino) imidazolines as prostacyclin receptor antagonists [corrected].
