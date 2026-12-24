<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL43543 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `15pgdh_CHEMBL43543` (`CHEMBL43543`, target `15pgdh`)

**Verdict:** `PK_LOW_EXPOSURE` | **Phase:** `Catalog` | **ChEMBL max_phase:** `None` | **PubChem:** CID 10427608

### 1. Physicochemical & Structural Alerts (RDKit)
- **InChIKey:** `HXPAIYGJHWKBPW-UHFFFAOYSA-N`
- **MW:** 344.41 g/mol | **ALogP:** 5.36 | **TPSA:** 46.53 A^2 | **HBD/HBA:** 1/2 | **RotB:** 6 | **Ro5 violations:** 1 | **QED:** 0.6127
- **PAINS:** None (0) | **Brenk:** Aliphatic_long_chain

### 2. ChEMBL Bioactivities & Off-Target Findings
- `Homo sapiens` (Homo sapiens): IC50 = 15600.0 nM, pChEMBL=4.81 (`CHEMBL1128354`, PMID:7752189)
- `Homo sapiens` (Homo sapiens): IC50 = 36400.0 nM, pChEMBL=4.44 (`CHEMBL1128354`, PMID:7752189)
- `ADMET` (N/A): IC50 = 23200.0 nM, pChEMBL=4.63 (`CHEMBL1128354`, PMID:7752189)
- `ADMET` (N/A): LD50 = 281.0 uM (`CHEMBL1128354`, PMID:7752189)
- `ADMET` (N/A): LD50 > 1000.0 uM (`CHEMBL1128354`, PMID:7752189)

### 3. Human Clinical Trials, Regulatory & PK Synthesis
- **Human PK parameters (`Cmax`, `AUC`, `t1/2`, `fu`, `%F`):** 0 human PK values found across ChEMBL, EuropePMC, ClinicalTrials.gov v2 (0 NCTs), OpenFDA (0 labels / 0 events), and PubChem.
- RDKit audit shows 0 PAINS alerts, 1 Brenk flag (`Aliphatic_long_chain` for the 4-carbon propoxy/butoxy spacer), 1 Ro5 violation (ALogP=5.36 > 5), MW 344.41, TPSA 46.53, and QED 0.6127.
- ChEMBL (`CHEMBL1128354`, `PMID:7752189`) records 5 bioactivities: weak inhibition of neutrophil adhesion (TNF-alpha IC50 = 15600.0 nM; PAF IC50 = 36400.0 nM), PMN activation IC50 = 23200.0 nM, and low cytotoxicity (PMN LD50 = 281.0 uM; endothelial cell LD50 > 1000.0 uM).
- Zero human clinical trials (ClinicalTrials.gov v2: 0), zero OpenFDA records (0), and zero human PK/Cmax/fu/%F data in EuropePMC (`CHEMBL43543`: 0; InChIKey: 0) or PubChem (CID 10427608).