<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL10242 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL10242 (`CHEMBL10242`)

**Target:** `15pgdh` (15-PGDH) | **Candidate:** `15pgdh_CHEMBL10242` | **Verdict:** **`PK_SAFETY_BLOCK`**

### 1. Identity & RDKit Physicochemical / Structural Profile
- **Identifiers:** ChEMBL `CHEMBL10242` (Pref. Name: `CHEMBL10242`, Type: Small molecule, Max Phase: `None`), PubChem CID `21876754` (`4,5-Dihydro-N-[4-[[4-[(tetrahydro-2H-pyran-4-yl)methoxy]phenyl]methyl]phenyl]-1H-imidazol-2-amine`), InChIKey `OQEBIHQSIWAWMH-UHFFFAOYSA-N`
- **Canonical SMILES:** `c1cc(NC2=NCCN2)ccc1Cc1ccc(OCC2CCOCC2)cc1`
- **RDKit Descriptors:** MW = **365.48 g/mol** | ALogP = **3.45** | TPSA = **54.88 Å²** | HBD = **2** | HBA = **5** | RotB = **6** | Rings = **4** | Ro5 Violations = **0** | QED = **0.8232**
- **Structural Alerts:** PAINS = `None (0)` | Brenk = `None (0)`

### 2. Human Clinical Trials, OpenFDA & PK / Cmax Evidence
- **ClinicalTrials.gov v2:** 0 registered human clinical trials (`hitCount = 0`).
- **OpenFDA Drug Labels:** 0 FDA-approved drug labels (`HTTP 404` / no matches).
- **EuropePMC Literature:** 0 indexed records matching `CHEMBL10242` or InChIKey `OQEBIHQSIWAWMH-UHFFFAOYSA-N`.
- **Human PK Parameters:** **0 human PK data** — `Cmax = N/A`, `Tmax = N/A`, `t1/2 = N/A`, `fu = N/A`, `%F = N/A`.

### 3. ChEMBL Bioactivity & Off-Target / Safety Signals
All 1 ChEMBL bioactivity records retrieved.

| Target (Organism) | Type | Value | pChEMBL | ChEMBL Doc / PMID | Assay Context |
| :--- | :--- | :--- | :--- | :--- | :--- |
| SH-SY5Y (Homo sapiens) | pKB | = 8.5 | — | `CHEMBL1146672` (`PMID:15013022`) | Compound was tested for antagonism of carbaprostacyclin-stimulated cAMP accumulation in human SH-SY5Y ... |

### 4. Verdict Rationale (`PK_SAFETY_BLOCK`)
Zero human clinical trials (0 NCTs), zero OpenFDA labels, and zero human PK/Cmax/fu/%F data (0 EuropePMC hits). ChEMBL (`CHEMBL1146672`, `PMID:15013022`) documents potent functional antagonism of carbaprostacyclin-stimulated cAMP accumulation in human SH-SY5Y neuroblastoma cells (`pKB = 8.5`, ~3.2 nM). Combined with its aryl-imidazoline pharmacophore, low-nanomolar autonomic/prostacyclin-cAMP off-target interference blocks safe systemic exposure.
