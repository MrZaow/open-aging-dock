<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL32740 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `15pgdh_CHEMBL32740` (`CHEMBL32740`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK` | **Phase:** `Catalog` | **ChEMBL max_phase:** `None` | **PubChem:** CID 44279329

### 1. Physicochemical & Structural Alerts (RDKit)
- **InChIKey:** `CBFKPANXJWRIIF-UHFFFAOYSA-N`
- **MW:** 389.46 g/mol | **ALogP:** 4.24 | **TPSA:** 65.64 A^2 | **HBD/HBA:** 1/3 | **RotB:** 2 | **Ro5 violations:** 0 | **QED:** 0.713
- **PAINS:** None (0) | **Brenk:** None (0)

### 2. ChEMBL Bioactivities & Off-Target Findings
- `Oxytocin receptor` (Homo sapiens): Ki = 125.89 nM, pChEMBL=6.90 (`CHEMBL1135944`, PMID:11992786)

### 3. Human Clinical Trials, Regulatory & PK Synthesis
- **Human PK parameters (`Cmax`, `AUC`, `t1/2`, `fu`, `%F`):** 0 human PK values found across ChEMBL, EuropePMC, ClinicalTrials.gov v2 (0 NCTs), OpenFDA (0 labels / 0 events), and PubChem.
- RDKit audit shows 0 PAINS alerts, 0 Brenk alerts, 0 Ro5 violations, MW 389.46, ALogP 4.24, TPSA 65.64, and QED 0.7130.
- ChEMBL (`CHEMBL1135944`, `PMID:11992786`) records potent off-target affinity at the human Oxytocin receptor: [3H]oxytocin displacement Ki = 125.89 nM (pChEMBL=6.90), creating a significant nanomolar human GPCR off-target block.
- Zero human clinical trials (ClinicalTrials.gov v2: 0), zero OpenFDA records (0), and zero human PK/Cmax/fu/%F data in EuropePMC (`CHEMBL32740`: 0; InChIKey: 0) or PubChem (CID 44279329).