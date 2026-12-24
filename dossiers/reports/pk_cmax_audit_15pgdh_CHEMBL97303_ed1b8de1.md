<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL97303 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `15pgdh_CHEMBL97303` (`CHEMBL97303`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK` | **Phase:** `Catalog` | **ChEMBL max_phase:** `None` | **PubChem:** CID 44327346, CID 136110886

### 1. Physicochemical & Structural Alerts (RDKit)
- **InChIKey:** `YGHKMLLTCNZHJQ-UHFFFAOYSA-N`
- **MW:** 389.45 g/mol | **ALogP:** 4.55 | **TPSA:** 36.75 A^2 | **HBD/HBA:** 1/2 | **RotB:** 6 | **Ro5 violations:** 0 | **QED:** 0.66
- **PAINS:** None (0) | **Brenk:** imine_1

### 2. ChEMBL Bioactivities & Off-Target Findings
- `C3a anaphylatoxin chemotactic receptor` (Homo sapiens): IC50 = 11410.0 nM, pChEMBL=4.94 (`CHEMBL1133826`, PMID:11597407)
- `Homo sapiens` (Homo sapiens): IC50 = 3100.0 nM, pChEMBL=5.51 (`CHEMBL1133826`, PMID:11597407)
- `Homo sapiens` (Homo sapiens): IC50 = 6500.0 nM, pChEMBL=5.19 (`CHEMBL1133826`, PMID:11597407)
- `C3a anaphylatoxin chemotactic receptor` (Homo sapiens): Inhibition = 44.0 % (`CHEMBL1133826`, PMID:11597407)
- `C3a anaphylatoxin chemotactic receptor` (Homo sapiens): Inhibition = 72.0 % (`CHEMBL1133826`, PMID:11597407)
- `C3a anaphylatoxin chemotactic receptor` (Homo sapiens): Inhibition = 73.0 % (`CHEMBL1133826`, PMID:11597407)

### 3. Human Clinical Trials, Regulatory & PK Synthesis
- **Human PK parameters (`Cmax`, `AUC`, `t1/2`, `fu`, `%F`):** 0 human PK values found across ChEMBL, EuropePMC, ClinicalTrials.gov v2 (0 NCTs), OpenFDA (0 labels / 0 events), and PubChem.
- RDKit structural audit flags Brenk alert `imine_1` (diiminoisoindoline bis-amidine reactive/hydrolytically labile imine motif; PAINS=0).
- ChEMBL records 6 bioactivities from `CHEMBL1133826` (`PMID:11597407`) showing complement C3a receptor antagonism (IC50 = 3100.0 nM in binding, 6500.0 nM in human eosinophil chemotaxis, 11410.0 nM in human neutrophils; 44%-73% inhibition in rat wheal model).
- No human clinical trials (ClinicalTrials.gov v2: 0), no OpenFDA labels/events (0), and no human PK/Cmax/fu/%F data in EuropePMC (`CHEMBL97303`: 0 hits; InChIKey: 0 hits) or PubChem (CID 44327346, CID 136110886).