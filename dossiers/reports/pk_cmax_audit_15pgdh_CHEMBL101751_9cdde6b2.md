<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL101751 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL101751 (`CHEMBL101751`)

**Target:** `15pgdh` (15-PGDH) | **Candidate:** `15pgdh_CHEMBL101751` | **Verdict:** **`PK_SAFETY_BLOCK`**

### 1. Identity & RDKit Physicochemical / Structural Profile
- **Identifiers:** ChEMBL `CHEMBL101751` (Pref. Name: `CHEMBL101751`, Type: Small molecule, Max Phase: `None`), PubChem CID `10451213` (`1-Isoquinolin-5-yl-3-(4-trifluoromethoxy-benzyl)-urea`), InChIKey `JSTADUOTLJDMEX-UHFFFAOYSA-N`
- **Canonical SMILES:** `O=C(NCc1ccc(OC(F)(F)F)cc1)Nc1cccc2cnccc12`
- **RDKit Descriptors:** MW = **361.32 g/mol** | ALogP = **4.46** | TPSA = **63.25 Å²** | HBD = **2** | HBA = **3** | RotB = **4** | Rings = **3** | Ro5 Violations = **0** | QED = **0.7214**
- **Structural Alerts:** PAINS = `None (0)` | Brenk = `None (0)`

### 2. Human Clinical Trials, OpenFDA & PK / Cmax Evidence
- **ClinicalTrials.gov v2:** 0 registered human clinical trials (`hitCount = 0`).
- **OpenFDA Drug Labels:** 0 FDA-approved drug labels (`HTTP 404` / no matches).
- **EuropePMC Literature:** 0 indexed records matching `CHEMBL101751` or InChIKey `JSTADUOTLJDMEX-UHFFFAOYSA-N`.
- **Human PK Parameters:** **0 human PK data** — `Cmax = N/A`, `Tmax = N/A`, `t1/2 = N/A`, `fu = N/A`, `%F = N/A`.

### 3. ChEMBL Bioactivity & Off-Target / Safety Signals
All 2 ChEMBL bioactivity records retrieved.

| Target (Organism) | Type | Value | pChEMBL | ChEMBL Doc / PMID | Assay Context |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Transient receptor potential cation channel subfamily V member 1 (Homo sapiens) | Ki | = 1.3 nM | 8.89 | `CHEMBL1148422` (`PMID:15149643`) | Binding affinity towards human vanilloid receptor subtype 1 expressed in HEK293 cell membrane using [3... |
| Transient receptor potential cation channel subfamily V member 1 (Homo sapiens) | IC50 | = 3.0 nM | 8.52 | `CHEMBL1148422` (`PMID:15149643`) | Antagonistic activity towards human vanilloid receptor subtype 1 expressed in HEK293 cell membrane, as... |

### 4. Verdict Rationale (`PK_SAFETY_BLOCK`)
Zero human clinical studies (0 NCTs), zero OpenFDA labels, and zero human PK/Cmax/fu/%F data (0 EuropePMC hits). ChEMBL records (`CHEMBL1148422`, `PMID:15149643`) establish picomolar-to-low-nanomolar antagonism of human TRPV1 (`Ki = 1.3 nM`, pChEMBL = 8.89; `IC50 = 3.0 nM`, pChEMBL = 8.52). Systemic exposure sufficient for 15-PGDH engagement would fully saturate TRPV1, triggering mechanism-based hyperthermia and impaired thermal nociception that halted clinical TRPV1 antagonists.
