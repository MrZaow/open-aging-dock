<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL103976 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL103976 (`CHEMBL103976`)

**Target:** `15pgdh` (15-PGDH) | **Candidate:** `15pgdh_CHEMBL103976` | **Verdict:** **`PK_SAFETY_BLOCK`**

### 1. Identity & RDKit Physicochemical / Structural Profile
- **Identifiers:** ChEMBL `CHEMBL103976` (Pref. Name: `CHEMBL103976`, Type: Small molecule, Max Phase: `None`), PubChem CID `10665209` (`(R)-6-(4-Benzylamino-quinazolin-7-yl)-5-methyl-4,5-dihydro-2H-pyridazin-3-one`), InChIKey `KJCLPXFGPVCAKL-CYBMUJFWSA-N`
- **Canonical SMILES:** `C[C@@H]1CC(=O)NN=C1c1ccc2c(NCc3ccccc3)ncnc2c1`
- **RDKit Descriptors:** MW = **345.41 g/mol** | ALogP = **3.1** | TPSA = **79.27 Å²** | HBD = **2** | HBA = **5** | RotB = **4** | Rings = **4** | Ro5 Violations = **0** | QED = **0.7614**
- **Structural Alerts:** PAINS = `None (0)` | Brenk = `None (0)`

### 2. Human Clinical Trials, OpenFDA & PK / Cmax Evidence
- **ClinicalTrials.gov v2:** 0 registered human clinical trials (`hitCount = 0`).
- **OpenFDA Drug Labels:** 0 FDA-approved drug labels (`HTTP 404` / no matches).
- **EuropePMC Literature:** 0 indexed records matching `CHEMBL103976` or InChIKey `KJCLPXFGPVCAKL-CYBMUJFWSA-N`.
- **Human PK Parameters:** **0 human PK data** — `Cmax = N/A`, `Tmax = N/A`, `t1/2 = N/A`, `fu = N/A`, `%F = N/A`.

### 3. ChEMBL Bioactivity & Off-Target / Safety Signals
All 4 ChEMBL bioactivity records retrieved.

| Target (Organism) | Type | Value | pChEMBL | ChEMBL Doc / PMID | Assay Context |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Phosphodiesterase 3 (Homo sapiens) | IC50 | = 4.9 nM | 8.31 | `CHEMBL1129295` (`PMID:8568820`) | Inhibition of canine heart Phosphodiesterase 3 |
| Phosphodiesterase 3B (Bos taurus) | IC50 | = 5.0 nM | 8.30 | `CHEMBL1129295` (`PMID:8568820`) | Inhibition of bovine arterial Phosphodiesterase 3 |
| Unchecked (N/A) | IC50 | > 10000.0 nM | — | `CHEMBL1129295` (`PMID:8568820`) | Inhibition of bovine arterial Phosphodiesterase 4 |
| cGMP-specific 3',5'-cyclic phosphodiesterase (Bos taurus) | IC50 | = 10.0 nM | 8.00 | `CHEMBL1129295` (`PMID:8568820`) | Inhibition of bovine arterial Phosphodiesterase 5 |

### 4. Verdict Rationale (`PK_SAFETY_BLOCK`)
Zero human clinical trials (0 NCTs), zero OpenFDA labels, and zero human PK/Cmax/fu/%F data (0 EuropePMC hits). ChEMBL (`CHEMBL1129295`, `PMID:8568820`) demonstrates potent inhibition of human PDE3 (`IC50 = 4.9 nM`, pChEMBL = 8.31), bovine PDE3B (`IC50 = 5.0 nM`, pChEMBL = 8.30), and bovine PDE5 (`IC50 = 10.0 nM`, pChEMBL = 8.00). Chronic systemic PDE3 inhibition on a cardiotonic pyridazinone scaffold is clinically contraindicated due to ventricular arrhythmia and excess mortality.
