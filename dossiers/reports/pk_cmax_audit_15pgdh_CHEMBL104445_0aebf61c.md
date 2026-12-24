<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL104445 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL104445 (`CHEMBL104445`)

**Target:** `15pgdh` (15-PGDH) | **Candidate:** `15pgdh_CHEMBL104445` | **Verdict:** **`PK_SAFETY_BLOCK`**

### 1. Identity & RDKit Physicochemical / Structural Profile
- **Identifiers:** ChEMBL `CHEMBL104445` (Pref. Name: `CHEMBL104445`, Type: Small molecule, Max Phase: `None`), PubChem CID `44334307` (`N-Isoquinolin-5-yl-3-(4-trifluoromethyl-phenyl)-propionamide`), InChIKey `VPMLEKNJLRSAQI-UHFFFAOYSA-N`
- **Canonical SMILES:** `O=C(CCc1ccc(C(F)(F)F)cc1)Nc1cccc2cnccc12`
- **RDKit Descriptors:** MW = **344.34 g/mol** | ALogP = **4.82** | TPSA = **41.99 Å²** | HBD = **1** | HBA = **2** | RotB = **4** | Rings = **3** | Ro5 Violations = **0** | QED = **0.7368**
- **Structural Alerts:** PAINS = `None (0)` | Brenk = `None (0)`

### 2. Human Clinical Trials, OpenFDA & PK / Cmax Evidence
- **ClinicalTrials.gov v2:** 0 registered human clinical trials (`hitCount = 0`).
- **OpenFDA Drug Labels:** 0 FDA-approved drug labels (`HTTP 404` / no matches).
- **EuropePMC Literature:** 0 indexed records matching `CHEMBL104445` or InChIKey `VPMLEKNJLRSAQI-UHFFFAOYSA-N`.
- **Human PK Parameters:** **0 human PK data** — `Cmax = N/A`, `Tmax = N/A`, `t1/2 = N/A`, `fu = N/A`, `%F = N/A`.

### 3. ChEMBL Bioactivity & Off-Target / Safety Signals
All 2 ChEMBL bioactivity records retrieved.

| Target (Organism) | Type | Value | pChEMBL | ChEMBL Doc / PMID | Assay Context |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Transient receptor potential cation channel subfamily V member 1 (Homo sapiens) | Ki | = 60.0 nM | 7.22 | `CHEMBL1148422` (`PMID:15149643`) | Binding affinity towards human vanilloid receptor subtype 1 expressed in HEK293 cell membrane using [3... |
| Transient receptor potential cation channel subfamily V member 1 (Homo sapiens) | IC50 | = 38.0 nM | 7.42 | `CHEMBL1148422` (`PMID:15149643`) | Antagonistic activity towards human vanilloid receptor subtype 1 expressed in HEK293 cell membrane, as... |

### 4. Verdict Rationale (`PK_SAFETY_BLOCK`)
Zero human clinical trials (0 NCTs), zero OpenFDA labels, and zero human PK/Cmax/fu/%F data (0 EuropePMC hits). ChEMBL (`CHEMBL1148422`, `PMID:15149643`) shows potent functional and binding antagonism of human TRPV1 (`IC50 = 38.0 nM`, pChEMBL = 7.42; `Ki = 60.0 nM`, pChEMBL = 7.22). Systemic target-engaging exposure would trigger on-target TRPV1 hyperthermia, loss of noxious heat sensation, and mechanistic opposition to PGE2-TRPV1 signaling.
