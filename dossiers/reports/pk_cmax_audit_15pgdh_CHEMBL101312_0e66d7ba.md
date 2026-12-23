<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL101312 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `15pgdh_CHEMBL101312` (`CHEMBL101312` -> target `15pgdh`)

**Verdict:** `PK_LOW_EXPOSURE`

### 1. Clinical & Regulatory Status (Live Queries)
- **ChEMBL Molecule (`CHEMBL101312`):** `max_phase=None`, `oral=False`, `parenteral=False`, `topical=False`, `first_approval=None`, `black_box_warning=0`, `withdrawn_flag=False`.
- **ClinicalTrials.gov v2:** `0` studies found.
- **OpenFDA (`drug/label` & `drug/event`):** `0` records found.
- **Human PK Parameters:** 0 reported human PK datasets (`Cmax`: N/A, `fu`: N/A, `%F`: N/A, `t1/2`: N/A). PubChem CID: `771426`; InChIKey: `MQSSJGZUEXNJCQ-UHFFFAOYSA-N`.

### 2. Physicochemical & Structural Alert Profile (RDKit)
- **Descriptors:** MW `341.43` Da | ALogP `2.97` | TPSA `35.58` A^2 | HBD `1` | HBA `3` | RotB `6`
- **Drug-likeness & Alerts:** Lipinski Ro5 violations `0` | QED `0.8774` | PAINS: `None (0 alerts)` | BRENK: `None (0 alerts)`
- **Docking Context (Shard):** Phase `Catalog`, Consensus `-9.755` kcal/mol, Max Tanimoto `0.197`.

### 3. Verified ChEMBL / PubChem Bioactivity & Literature Evidence
- `CHEMBL693824` [B] | Target: Histamine H1 receptor (`CHEMBL3943`, Cavia porcellus) | IC50 = 1318.0 nM (pChEMBL 5.88) | PMID:1977909 — Antihistaminic activity against Histamine H1 receptor was measured on isolated terminal part of guinea pig ileum
- `CHEMBL693824` [B] | Target: Histamine H1 receptor (`CHEMBL3943`, Cavia porcellus) | IC50 = 0.31 ug.mL-1 | PMID:1977909 — Antihistaminic activity against Histamine H1 receptor was measured on isolated terminal part of guinea pig ileum
- `CHEMBL3062221` [B] | Target: Histamine H1 receptor (`CHEMBL3943`, Cavia porcellus) | Activity = 1.318 uM/L | Doc:CHEMBL3046096 — Antagonist activity at histamine H1 receptor in Cavia porcellus (guinea pig) ileum
- **PubChem BioAssay Summary (CID `771426`):** `3` recorded assay rows matching ChEMBL curation.
- **EuropePMC:** `PMID:1977909` (1990): Synthesis, biological evaluation, and quantitative structure-activity relationship analysis of [beta-(Aroylamino)ethyl]piperazines and -piperidines and [2-[(Arylamino)carbonyl]ethyl]piperazines, -pyrazinopyridoindoles, and -pyrazinoisoquinolines. A new class of potent H1 antagonists.

### 4. PK / Safety Conclusion
CHEMBL101312 has 0 human clinical trials, FDA labels/events, or human PK (Cmax, fu, %F). ChEMBL lists only micromolar guinea pig histamine H1 antagonism (IC50 1318.0 nM, PMID:1977909). RDKit properties satisfy Lipinski Ro5 (0 violations, QED 0.8774, PAINS 0, BRENK 0), leaving systemic exposure uncharacterized.