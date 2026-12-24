<!-- task_key=pk_cmax_audit:hsd11b1_CHEMBL94286 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `hsd11b1_CHEMBL94286` (`CHEMBL94286`, target `hsd11b1`)

**Verdict:** `PK_SAFETY_BLOCK` | **Phase:** `Catalog` | **ChEMBL max_phase:** `None` | **PubChem:** CID 23433462

### 1. Physicochemical & Structural Alerts (RDKit)
- **InChIKey:** `WLCNSVBDDHMXCH-UHFFFAOYSA-N`
- **MW:** 275.35 g/mol | **ALogP:** 4.51 | **TPSA:** 29.1 A^2 | **HBD/HBA:** 1/2 | **RotB:** 0 | **Ro5 violations:** 0 | **QED:** 0.6539
- **PAINS:** None (0) | **Brenk:** None (0)

### 2. ChEMBL Bioactivities & Off-Target Findings
- `Progesterone receptor` (Homo sapiens): IC50 = 353.0 nM, pChEMBL=6.45 (`CHEMBL1131351`, PMID:9873612)
- `Progesterone receptor` (Homo sapiens): Efficacy = 91.0 % (`CHEMBL1131351`, PMID:9873612)
- `Progesterone receptor` (Homo sapiens): Ki = 3553.0 nM, pChEMBL=5.45 (`CHEMBL1131351`, PMID:9873612)
- `Progesterone receptor` (Homo sapiens): Ki = 3548.13 nM, pChEMBL=5.45 (`CHEMBL1138094`, PMID:16821785)

### 3. Human Clinical Trials, Regulatory & PK Synthesis
- **Human PK parameters (`Cmax`, `AUC`, `t1/2`, `fu`, `%F`):** 0 human PK values found across ChEMBL, EuropePMC, ClinicalTrials.gov v2 (0 NCTs), OpenFDA (0 labels / 0 events), and PubChem.
- RDKit audit shows 0 PAINS alerts, 0 Brenk alerts, 0 Ro5 violations, MW 275.35, ALogP 4.51, low TPSA 29.10, RotB=0, and QED 0.6539.
- ChEMBL records 4 human Progesterone Receptor (PR) off-target activities: hPR-B antagonist IC50 = 353.0 nM (pChEMBL=6.45, Efficacy=91.0%, `CHEMBL1131351`, `PMID:9873612`), hPR-A Ki = 3553.0 nM (`PMID:9873612`), and PR displacement Ki = 3548.13 nM (`CHEMBL1138094`, `PMID:16821785`), representing an endocrine antiprogestin liability.
- Zero human clinical trials (ClinicalTrials.gov v2: 0), zero OpenFDA records (0), and zero human PK/Cmax/fu/%F data in EuropePMC (`CHEMBL94286`: 0; InChIKey: 0) or PubChem (CID 23433462).