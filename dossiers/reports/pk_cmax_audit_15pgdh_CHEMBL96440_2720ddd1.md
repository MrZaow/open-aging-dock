<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL96440 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `15pgdh_CHEMBL96440` (`CHEMBL96440`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK` | **Phase:** `Catalog` | **ChEMBL max_phase:** `None` | **PubChem:** CID 33954335

### 1. Physicochemical & Structural Alerts (RDKit)
- **InChIKey:** `XBDDIYJRGSSCAK-UHFFFAOYSA-N`
- **MW:** 309.34 g/mol | **ALogP:** 3.88 | **TPSA:** 46.92 A^2 | **HBD/HBA:** 1/2 | **RotB:** 3 | **Ro5 violations:** 0 | **QED:** 0.7978
- **PAINS:** None (0) | **Brenk:** None (0)

### 2. ChEMBL Bioactivities & Off-Target Findings
- `Rattus norvegicus` (Rattus norvegicus): IC50 = 110.0 nM, pChEMBL=6.96 (`CHEMBL1130610`, PMID:9873623)
- `Homo sapiens` (Homo sapiens): IC50 = 1100.0 nM, pChEMBL=5.96 (`CHEMBL1130610`, PMID:9873623)

### 3. Human Clinical Trials, Regulatory & PK Synthesis
- **Human PK parameters (`Cmax`, `AUC`, `t1/2`, `fu`, `%F`):** 0 human PK values found across ChEMBL, EuropePMC, ClinicalTrials.gov v2 (0 NCTs), OpenFDA (0 labels / 0 events), and PubChem.
- RDKit audit shows 0 PAINS alerts, 0 Brenk alerts, 0 Ro5 violations, MW 309.34, ALogP 3.88, TPSA 46.92, and QED 0.7978.
- ChEMBL (`CHEMBL1130610`, `PMID:9873623`) records potent immunosuppressive activity in mixed leukocyte response (MLR) assays: *Rattus norvegicus* MLR IC50 = 110.0 nM (pChEMBL=6.96) and *Homo sapiens* HMLR IC50 = 1100.0 nM (pChEMBL=5.96), presenting a major immunotoxicity/immunosuppression off-target block.
- Zero human clinical trials (ClinicalTrials.gov v2: 0), zero OpenFDA records (0), and zero human PK/Cmax/fu/%F data in EuropePMC (`CHEMBL96440`: 0; InChIKey: 0) or PubChem (CID 33954335).