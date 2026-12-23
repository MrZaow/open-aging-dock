<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL101869 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL101869 (`CHEMBL101869`)

**Target:** `15pgdh` (15-PGDH) | **Candidate:** `15pgdh_CHEMBL101869` | **Verdict:** **`PK_SAFETY_BLOCK`**

### 1. Identity & RDKit Physicochemical / Structural Profile
- **Identifiers:** ChEMBL `CHEMBL101869` (Pref. Name: `CHEMBL101869`, Type: Small molecule, Max Phase: `None`), PubChem CID `44331277` (`1'-(2-naphthalen-1-ylethyl)spiro[3H-chromene-2,4'-piperidine]-4-one`), InChIKey `CIBARXUQAXSAER-UHFFFAOYSA-N`
- **Canonical SMILES:** `O=C1CC2(CCN(CCc3cccc4ccccc34)CC2)Oc2ccccc21`
- **RDKit Descriptors:** MW = **371.48 g/mol** | ALogP = **4.88** | TPSA = **29.54 Å²** | HBD = **0** | HBA = **3** | RotB = **3** | Rings = **5** | Ro5 Violations = **0** | QED = **0.657**
- **Structural Alerts:** PAINS = `None (0)` | Brenk = `None (0)`

### 2. Human Clinical Trials, OpenFDA & PK / Cmax Evidence
- **ClinicalTrials.gov v2:** 0 registered human clinical trials (`hitCount = 0`).
- **OpenFDA Drug Labels:** 0 FDA-approved drug labels (`HTTP 404` / no matches).
- **EuropePMC Literature:** 0 indexed records matching `CHEMBL101869` or InChIKey `CIBARXUQAXSAER-UHFFFAOYSA-N`.
- **Human PK Parameters:** **0 human PK data** — `Cmax = N/A`, `Tmax = N/A`, `t1/2 = N/A`, `fu = N/A`, `%F = N/A`.

### 3. ChEMBL Bioactivity & Off-Target / Safety Signals
All 3 ChEMBL bioactivity records retrieved.

| Target (Organism) | Type | Value | pChEMBL | ChEMBL Doc / PMID | Assay Context |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Alpha-1D adrenergic receptor (Homo sapiens) | Ki | = 67.0 nM | 7.17 | `CHEMBL1132031` (`PMID:10021947`) | Displacement of [125I]HEAT from human Alpha-1D adrenergic receptor expressed in HEK cells |
| Alpha-1B adrenergic receptor (Homo sapiens) | Ki | = 48.0 nM | 7.32 | `CHEMBL1132031` (`PMID:10021947`) | Displacement of [125I]HEAT from human Alpha-1B adrenergic receptor expressed in LM cells |
| Alpha-1A adrenergic receptor (Homo sapiens) | Ki | = 53.0 nM | 7.28 | `CHEMBL1132031` (`PMID:10021947`) | Displacement of [125I]HEAT from human Alpha-1C adrenergic receptor expressed in CHO cells |

### 4. Verdict Rationale (`PK_SAFETY_BLOCK`)
Zero human clinical trials (0 NCTs), zero OpenFDA labels, and zero human PK/Cmax/fu/%F data (0 EuropePMC hits). ChEMBL binding data (`CHEMBL1132031`, `PMID:10021947`) show potent sub-100 nM affinity across all three human alpha-1 adrenergic subtypes: alpha-1B (`Ki = 48.0 nM`, pChEMBL = 7.32), alpha-1A (`Ki = 53.0 nM`, pChEMBL = 7.28), and alpha-1D (`Ki = 67.0 nM`, pChEMBL = 7.17). Any systemic free Cmax approaching nanomolar target exposure carries acute orthostatic hypotension, syncope, and fall risk in aged cohorts.
