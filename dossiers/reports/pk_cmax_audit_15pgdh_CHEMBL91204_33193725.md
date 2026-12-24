<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL91204 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL91204 (`CHEMBL91204`)

**Verdict:** `PK_SAFETY_BLOCK` (potent human platelet PDE3 inhibitor)

### 1. Clinical, Regulatory & Human PK Status
- **ChEMBL Status:** `pref_name=None`, `max_phase=None`, `oral=False`, mechanisms=0, drug_indications=0
- **ClinicalTrials.gov v2:** 0 registered studies (`NCT` count = 0)
- **OpenFDA Drug Labels:** 0 approved/indexed labels
- **PubChem:** CID 15005608; Formula `C20H24N4O2`; InChIKey `IAUZGCNQOIQSCT-UHFFFAOYSA-N`
- **Human PK Parameters:** **0 human PK data** (Cmax = N/A, fu = N/A, %F = N/A, t1/2 = N/A)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 352.44 Da | **ALogP:** 3.49 | **TPSA:** 82.11 A^2
- **HBD / HBA / RotB:** 2 / 4 / 5 | **Lipinski Ro5 violations:** 0 | **QED:** 0.6887
- **PAINS:** 0 alerts | **Brenk:** Aliphatic_long_chain

### 3. Safety & Off-Target Evidence (ChEMBL / Literature)
In ChEMBL document CHEMBL1125485 (J Med Chem 1992; PMID:1321910; DOI:10.1021/jm00092a019), CHEMBL91204 shows potent human platelet Phosphodiesterase 3 inhibition (CHEMBL2094125: IC50 = 60.0 nM, pChEMBL = 7.22) and functional inhibition of platelet aggregation in rabbit PRP induced by collagen (CHEMBL374: EC50 = 170.0 nM, pChEMBL = 6.77) and ADP (CHEMBL2001: EC50 = 420.0 nM, pChEMBL = 6.38), as well as human PRP ADP-induced aggregation (CHEMBL2001: EC50 = 15520.0 nM, pChEMBL = 4.81). RDKit also flags a Brenk alert (Aliphatic_long_chain). Potent nM PDE3 inhibition and antiplatelet activity create hemorrhage and chronic PDE3-class cardiac mortality risks.

**Verified ChEMBL Bioactivities:**
- `CHEMBL2094125` (Phosphodiesterase 3 / Homo sapiens): IC50 = 60.0 nM (pChEMBL=7.22) [`CHEMBL1125485`]
- `CHEMBL2001` (P2Y purinoceptor 12 / Homo sapiens): EC50 = 420.0 nM (pChEMBL=6.38) [`CHEMBL1125485`]
- `CHEMBL374` (Oryctolagus cuniculus / Oryctolagus cuniculus): EC50 = 170.0 nM (pChEMBL=6.77) [`CHEMBL1125485`]
- `CHEMBL2001` (P2Y purinoceptor 12 / Homo sapiens): EC50 = 15520.0 nM (pChEMBL=4.81) [`CHEMBL1125485`]
- `CHEMBL2652` (cGMP-dependent 3',5'-cyclic phosphodiesterase / Homo sapiens): IC50  None nM [`CHEMBL1125485`]

**Verified ChEMBL Source Documents:**
- `CHEMBL1125485` (J Med Chem 1992, PMID:1321910, DOI:10.1021/jm00092a019): Inhibitors of blood platelet cAMP phosphodiesterase. 2. Structure-activity relationships associated with 1,3-dihydro-2H-imidazo[4,5-b]quinolin-2-ones substituted with functionalized side chains.
