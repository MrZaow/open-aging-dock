<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL55977 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `15pgdh_CHEMBL55977` (`CHEMBL55977`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK` | **Phase:** `Catalog` | **ChEMBL max_phase:** `None` | **PubChem:** CID 60303

### 1. Physicochemical & Structural Alerts (RDKit)
- **InChIKey:** `MVDXXGIBARMXSA-UHFFFAOYSA-N`
- **MW:** 353.44 g/mol | **ALogP:** 3.52 | **TPSA:** 55.4 A^2 | **HBD/HBA:** 1/4 | **RotB:** 4 | **Ro5 violations:** 0 | **QED:** 0.9137
- **PAINS:** None (0) | **Brenk:** thioester

### 2. ChEMBL Bioactivities & Off-Target Findings
- `Unchecked` (N/A): 2-DG uptake stimulation = 0.91 (`CHEMBL1125908`, PMID:1992133)
- `Unchecked` (N/A): 2-DG uptake stimulation = 1.29 (`CHEMBL1125908`, PMID:1992133)
- `Unchecked` (N/A): 2-DG uptake stimulation = 1.14 (`CHEMBL1125908`, PMID:1992133)
- `3T3-L1` (Mus musculus): GT fold stimulation = 1.14 (`CHEMBL1125908`, PMID:1992133)
- `3T3-L1` (Mus musculus): GT fold stimulation = 1.48 (`CHEMBL1125908`, PMID:1992133)
- `Mus musculus` (Mus musculus): Glucose normalisation = 91.0 % (`CHEMBL1125908`, PMID:1992133)
- `Mus musculus` (Mus musculus): Glucose normalisation = 70.0 % (`CHEMBL1125908`, PMID:1992133)
- `Mus musculus` (Mus musculus): Glucose normalisation = 48.0 % (`CHEMBL1125908`, PMID:1992133)
- `Mus musculus` (Mus musculus): Glucose normalisation = 29.0 % (`CHEMBL1125908`, PMID:1992133)
- `Mus musculus` (Mus musculus): Normalization = 91.0 % (`CHEMBL1126043`, PMID:1588563)
- `Mus musculus` (Mus musculus): Normalization = 70.0 % (`CHEMBL1126043`, PMID:1588563)
- `Mus musculus` (Mus musculus): Normalization = 48.0 % (`CHEMBL1126043`, PMID:1588563)

### 3. Human Clinical Trials, Regulatory & PK Synthesis
- **Human PK parameters (`Cmax`, `AUC`, `t1/2`, `fu`, `%F`):** 0 human PK values found across ChEMBL, EuropePMC, ClinicalTrials.gov v2 (0 NCTs), OpenFDA (0 labels / 0 events), and PubChem.
- RDKit audit flags Brenk alert `thioester` on the 1,3-thiazolidine-2,4-dione (TZD) heterocycle (PAINS=0, Ro5=0, MW 353.44, ALogP 3.52, TPSA 55.40, QED 0.9137).
- ChEMBL `CHEMBL55977` (PubChem CID 60303) represents racemic englitazone (`CP-68722`), with 12 preclinical antidiabetic records (`CHEMBL1125908`/`PMID:1992133`, `CHEMBL1126043`/`PMID:1588563`, e.g., mouse glucose normalization 91.0% at 25 mg/kg po, 70.0% at 10 mg/kg, 48.0% at 5 mg/kg, 29.0% at 2.5 mg/kg). The resolved clinical form `CHEMBL17669` (`ENGLITAZONE`, `max_phase=2.0`, PubChem CID 6918151, sodium salt `CHEMBL3989578`/`CP-72,467-2`) adds 15 ChEMBL activities including human PPAR-gamma EC50 = 1000.0 nM (`CHEMBL3046024`, pChEMBL=6.00) and mouse PPAR-gamma EC50 = 13000.0 nM (`CHEMBL1129472`, `PMID:8576907`).
- Safety liabilities in EuropePMC literature: englitazone sodium inhibits K_ATP channels in CRI-G1 insulin-secreting cells with IC50 = 8 uM (`PMID:9179397`, also `PMID:10864893` Kir6.2-SUR1), and late-gestation administration in rats induces delayed fetal body growth and fetal/neonatal insulin resistance (`PMID:15810879`), alongside canonical TZD PPAR-gamma class fluid-retention/bone/metabolic liabilities.
- Human PK/Trials gap: ClinicalTrials.gov v2 returns 0 NCT studies, OpenFDA returns 0 labels and 0 adverse event reports, and EuropePMC / PubChem PUG-View (`DrugBank DB14035`) contain 0 published human plasma PK parameters (`Cmax`, `AUC`, `t1/2`, `fu`, or `%F`).