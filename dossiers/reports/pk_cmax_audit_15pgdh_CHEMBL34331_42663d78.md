<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL34331 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `15pgdh_CHEMBL34331` (`CHEMBL34331`, target `15pgdh`)

**Verdict:** `PK_LOW_EXPOSURE` | **Phase:** `Catalog` | **ChEMBL max_phase:** `None` | **PubChem:** CID 10340350

### 1. Physicochemical & Structural Alerts (RDKit)
- **InChIKey:** `NEIURIYDQMKXIG-UHFFFAOYSA-N`
- **MW:** 390.48 g/mol | **ALogP:** 5.79 | **TPSA:** 55.76 A^2 | **HBD/HBA:** 1/4 | **RotB:** 3 | **Ro5 violations:** 1 | **QED:** 0.6739
- **PAINS:** None (0) | **Brenk:** isolated_alkene

### 2. ChEMBL Bioactivities & Off-Target Findings
- `NON-PROTEIN TARGET` (N/A): Inhibition = 48.3 % (`CHEMBL1131718`, PMID:10360751)
- `NON-PROTEIN TARGET` (N/A): Inhibition = 54.1 % (`CHEMBL1131718`, PMID:10360751)
- `NON-PROTEIN TARGET` (N/A): Inhibition = 62.2 % (`CHEMBL1131718`, PMID:10360751)
- `NON-PROTEIN TARGET` (N/A): Inhibition = 78.1 % (`CHEMBL1131718`, PMID:10360751)
- `NON-PROTEIN TARGET` (N/A): IC50 = 0.7 ug.mL-1 (`CHEMBL1131718`, PMID:10360751)
- `NON-PROTEIN TARGET` (N/A): CC50 = 16.8 ug.mL-1 (`CHEMBL1131718`, PMID:10360751)
- `Unchecked` (N/A): No. of pits = 74.0 (`CHEMBL1131718`, PMID:10360751)
- `Unchecked` (N/A): No. of pits = 68.0 (`CHEMBL1131718`, PMID:10360751)
- `Unchecked` (N/A): No. of pits = 54.0 (`CHEMBL1131718`, PMID:10360751)
- `Unchecked` (N/A): No. of pits = 32.0 (`CHEMBL1131718`, PMID:10360751)

### 3. Human Clinical Trials, Regulatory & PK Synthesis
- **Human PK parameters (`Cmax`, `AUC`, `t1/2`, `fu`, `%F`):** 0 human PK values found across ChEMBL, EuropePMC, ClinicalTrials.gov v2 (0 NCTs), OpenFDA (0 labels / 0 events), and PubChem.
- RDKit audit shows 0 PAINS alerts, 1 Brenk flag (`isolated_alkene` on the prenyl chain), 1 Ro5 violation (high lipophilicity ALogP=5.79 > 5), MW 390.48, TPSA 55.76, and QED 0.6739.
- ChEMBL `CHEMBL34331` (`CHEMBL1131718`, `PMID:10360751`) reports 10 records on (+/-)-shinflavanone: osteoclast-like cell bone resorption pit inhibition IC50 = 0.7 ug.mL-1 and osteoclastic cytotoxicity CC50 = 16.8 ug.mL-1 (~43 uM, weak-moderate).
- Related stereoisomer `CHEMBL590635` (`SHINFLAVANONE`, PubChem CID 197678) reports 12 ChEMBL records (`CHEMBL1158505` / `PMID:20022509` PPAR-gamma screening; `CHEMBL4052601` / `PMID:28140583` human PTP1B IC50 = 5000.0 nM, Nrf2 fold-change 1.4, and modest cell line growth inhibition: MCF7 36.5%, SW480 25.0%, HepG2 16.9%, RAW264.7 11.3%, A549 5.1%).
- Zero human clinical trials (ClinicalTrials.gov v2: 0), zero OpenFDA records (0), and zero human PK/Cmax/fu/%F data in EuropePMC or PubChem (CID 10340350).