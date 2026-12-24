<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3318330 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `15pgdh_CHEMBL3318330` (`CHEMBL3318330`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK` | **Phase:** `Catalog` | **ChEMBL max_phase:** `None` | **PubChem:** CID 304871, CID 2806436

### 1. Physicochemical & Structural Alerts (RDKit)
- **InChIKey:** `JBTPUMQIJZGWRT-UHFFFAOYSA-N`
- **MW:** 397.81 g/mol | **ALogP:** 4.88 | **TPSA:** 64.92 A^2 | **HBD/HBA:** 2/3 | **RotB:** 4 | **Ro5 violations:** 0 | **QED:** 0.7218
- **PAINS:** None (0) | **Brenk:** Thiocarbonyl_group

### 2. ChEMBL Bioactivities & Off-Target Findings
- `Indoleamine 2,3-dioxygenase 1` (Homo sapiens): IC50 = 7000.0 nM, pChEMBL=5.16 (`CHEMBL3351924`, PMID:25036789)
- `Indoleamine 2,3-dioxygenase 1` (Homo sapiens): IC50 = 6300.0 nM, pChEMBL=5.20 (`CHEMBL3351924`, PMID:25036789)
- `Indoleamine 2,3-dioxygenase 1` (Mus musculus): IC50 (no value) (`CHEMBL3351924`, PMID:25036789)
- `Tryptophan 2,3-dioxygenase` (Mus musculus): IC50 (no value) (`CHEMBL3351924`, PMID:25036789)
- `ADMET` (N/A): LD50 > 25.0 uM (`CHEMBL3351924`, PMID:25036789)
- `Indoleamine 2,3-dioxygenase 1` (Homo sapiens): IC50 = 71000.0 nM, pChEMBL=4.15 (`CHEMBL3351924`, PMID:25036789)
- `No relevant target` (N/A): Solubility = 1000000.0 nM (`CHEMBL3351924`, PMID:25036789)
- `Indoleamine 2,3-dioxygenase 1` (Homo sapiens): Inhibition = 100.0 % (`CHEMBL3351924`, PMID:25036789)

### 3. Human Clinical Trials, Regulatory & PK Synthesis
- **Human PK parameters (`Cmax`, `AUC`, `t1/2`, `fu`, `%F`):** 0 human PK values found across ChEMBL, EuropePMC, ClinicalTrials.gov v2 (0 NCTs), OpenFDA (0 labels / 0 events), and PubChem.
- RDKit audit flags Brenk reactive alert `Thiocarbonyl_group` on the cyano-thioacetamide scaffold (PAINS=0, Ro5=0, QED=0.7218).
- ChEMBL (`CHEMBL3351924`, `PMID:25036789`) reports 8 bioactivities: human IDO1 IC50 = 6300.0 nM, 7000.0 nM, and 71000.0 nM; mouse P815B cell cytotoxicity LD50 > 25.0 uM; pH 6.5 buffer solubility = 1000000.0 nM. Note `PMID:25036789` specifically evaluated HTS IDO1 hits for unspecific mechanisms such as chemical reactivity, redox cycling, or aggregation.
- Zero human clinical trials (ClinicalTrials.gov v2: 0), zero OpenFDA records (0), and zero human PK/Cmax/fu/%F data in EuropePMC (`CHEMBL3318330`: 0; InChIKey: 0) or PubChem (CID 304871, CID 2806436).