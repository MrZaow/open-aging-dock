<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL103063 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL103063 (`CHEMBL103063`)

**Target:** `15pgdh` (15-PGDH) | **Candidate:** `15pgdh_CHEMBL103063` | **Verdict:** **`PK_SAFETY_BLOCK`**

### 1. Identity & RDKit Physicochemical / Structural Profile
- **Identifiers:** ChEMBL `CHEMBL103063` (Pref. Name: `CHEMBL103063`, Type: Small molecule, Max Phase: `None`), PubChem CID `9998550` (`Urea, N-5-isoquinolinyl-N'-[2-[4-(trifluoromethyl)phenyl]ethyl]-`), InChIKey `GVBJQELVGBOZCZ-UHFFFAOYSA-N`
- **Canonical SMILES:** `O=C(NCCc1ccc(C(F)(F)F)cc1)Nc1cccc2cnccc12`
- **RDKit Descriptors:** MW = **359.35 g/mol** | ALogP = **4.62** | TPSA = **54.02 Å²** | HBD = **2** | HBA = **2** | RotB = **4** | Rings = **3** | Ro5 Violations = **0** | QED = **0.7143**
- **Structural Alerts:** PAINS = `None (0)` | Brenk = `None (0)`

### 2. Human Clinical Trials, OpenFDA & PK / Cmax Evidence
- **ClinicalTrials.gov v2:** 0 registered human clinical trials (`hitCount = 0`).
- **OpenFDA Drug Labels:** 0 FDA-approved drug labels (`HTTP 404` / no matches).
- **EuropePMC Literature:** 0 indexed records matching `CHEMBL103063` or InChIKey `GVBJQELVGBOZCZ-UHFFFAOYSA-N`.
- **Human PK Parameters:** **0 human PK data** — `Cmax = N/A`, `Tmax = N/A`, `t1/2 = N/A`, `fu = N/A`, `%F = N/A`.

### 3. ChEMBL Bioactivity & Off-Target / Safety Signals
All 3 ChEMBL bioactivity records retrieved.

| Target (Organism) | Type | Value | pChEMBL | ChEMBL Doc / PMID | Assay Context |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Transient receptor potential cation channel subfamily V member 1 (Homo sapiens) | Ki | = 22.0 nM | 7.66 | `CHEMBL1148422` (`PMID:15149643`) | Binding affinity towards human vanilloid receptor subtype 1 expressed in HEK293 cell membrane using [3... |
| Transient receptor potential cation channel subfamily V member 1 (Homo sapiens) | IC50 | = 19.0 nM | 7.72 | `CHEMBL1148422` (`PMID:15149643`) | Antagonistic activity towards human vanilloid receptor subtype 1 expressed in HEK293 cell membrane, as... |
| Transient receptor potential cation channel subfamily V member 1 (Homo sapiens) | IC50 | = 19.0 nM | 7.72 | `CHEMBL1142650` (`PMID:15689158`) | Inhibition of binding to human vanilloid receptor subtype VR1 |

### 4. Verdict Rationale (`PK_SAFETY_BLOCK`)
Zero human clinical trials (0 NCTs), zero OpenFDA labels, and zero human PK/Cmax/fu/%F data (0 EuropePMC hits). Two ChEMBL studies (`CHEMBL1148422` / `PMID:15149643` and `CHEMBL1142650` / `PMID:15689158`) verify potent human TRPV1 antagonism (`IC50 = 19.0 nM`, pChEMBL = 7.72; `Ki = 22.0 nM`, pChEMBL = 7.66). Achieving systemic 15-PGDH coverage would block TRPV1 in vivo, causing unmanageable hyperthermia and thermal sensory deficits.
