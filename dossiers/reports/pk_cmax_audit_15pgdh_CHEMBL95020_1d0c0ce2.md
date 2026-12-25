<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL95020 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL95020 (`CHEMBL95020`)

**Verdict:** `PK_SAFETY_BLOCK` (potent human acetylcholinesterase (AChE) inhibitor)

### 1. Clinical, Regulatory & Human PK Status
- **ChEMBL Status:** `pref_name=None`, `max_phase=None`, `oral=False`, mechanisms=0, drug_indications=0
- **ClinicalTrials.gov v2:** 0 registered studies (`NCT` count = 0)
- **OpenFDA Drug Labels:** 0 approved/indexed labels
- **PubChem:** CID 135517369; Formula `C23H25N3O2`; InChIKey `OICRNZHKHYSUOP-UHFFFAOYSA-N`
- **Human PK Parameters:** **0 human PK data** (Cmax = N/A, fu = N/A, %F = N/A, t1/2 = N/A)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 375.47 Da | **ALogP:** 4.17 | **TPSA:** 58.37 A^2
- **HBD / HBA / RotB:** 1 / 4 / 5 | **Lipinski Ro5 violations:** 0 | **QED:** 0.7272
- **PAINS:** 0 alerts | **Brenk:** 0 alerts

### 3. Safety & Off-Target Evidence (ChEMBL / Literature)
Across four ChEMBL documents—CHEMBL1128477 (J Med Chem 1995; PMID:7636841), CHEMBL1138798 (PMID:15481986), CHEMBL1155460 (PMID:20053484), and CHEMBL1649350 (PMID:21074294)—CHEMBL95020 potently inhibits human Acetylcholinesterase (CHEMBL220: IC50 = 3.6 nM / 3.631 nM, Ki = 3.631 nM, pChEMBL = 8.44), with 600-fold selectivity over human Butyrylcholinesterase (CHEMBL1914: IC50 = 2200.0 nM, pChEMBL = 5.66; Ratio = 600.0, CHEMBL612545). Single-digit nanomolar AChE inhibition poses acute cholinergic crisis, bradycardia, and GI/CNS off-target toxicity.

**Verified ChEMBL Bioactivities:**
- `CHEMBL220` (Acetylcholinesterase / Homo sapiens): IC50 = 3.6 nM (pChEMBL=8.44) [`CHEMBL1128477`]
- `CHEMBL1914` (Cholinesterase / Homo sapiens): IC50 = 2200.0 nM (pChEMBL=5.66) [`CHEMBL1128477`]
- `CHEMBL612545` (Unchecked / None): Ratio = 600.0 [`CHEMBL1128477`]
- `CHEMBL220` (Acetylcholinesterase / Homo sapiens): IC50 = 3.6 nM (pChEMBL=8.44) [`CHEMBL1138798`]
- `CHEMBL220` (Acetylcholinesterase / Homo sapiens): Ki = 3.631 nM (pChEMBL=8.44) [`CHEMBL1138798`]
- `CHEMBL220` (Acetylcholinesterase / Homo sapiens): IC50 = 3.6 nM (pChEMBL=8.44) [`CHEMBL1155460`]
- `CHEMBL220` (Acetylcholinesterase / Homo sapiens): IC50 = 3.631 nM (pChEMBL=8.44) [`CHEMBL1649350`]

**Verified ChEMBL Source Documents:**
- `CHEMBL1128477` (J Med Chem 1995, PMID:7636841, DOI:10.1021/jm00015a002): 5,7-dihydro-3-[2-[1-(phenylmethyl)-4-piperidinyl]ethyl]-6H- pyrrolo[3,2-f]-1,2-benzisoxazol-6-one: a potent and centrally-selective inhibitor of acetylcholinesterase with an improved margin of safety.
- `CHEMBL1138798` (J Med Chem 2004, PMID:15481986, DOI:10.1021/jm049695v): A docking score function for estimating ligand-protein interactions: application to acetylcholinesterase inhibition.
- `CHEMBL1155460` (Eur J Med Chem 2010, PMID:20053484, DOI:10.1016/j.ejmech.2009.12.038): Prediction of acetylcholinesterase inhibitors and characterization of correlative molecular descriptors by machine learning methods.
- `CHEMBL1649350` (Eur J Med Chem 2011, PMID:21074294, DOI:10.1016/j.ejmech.2010.10.009): Receptor-dependent (RD) 3D-QSAR approach of a series of benzylpiperidine inhibitors of human acetylcholinesterase (HuAChE).
