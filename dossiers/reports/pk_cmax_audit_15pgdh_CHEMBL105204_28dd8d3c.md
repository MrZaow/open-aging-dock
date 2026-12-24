<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL105204 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL105204 (`CHEMBL105204`)

**Target:** `15pgdh` (15-PGDH) | **Candidate:** `15pgdh_CHEMBL105204` | **Verdict:** **`PK_SAFETY_BLOCK`**

### 1. Identity & RDKit Physicochemical / Structural Profile
- **Identifiers:** ChEMBL `CHEMBL105204` (Pref. Name: `CHEMBL105204`, Type: Small molecule, Max Phase: `None`), PubChem CID `10271949` (`3-{1-[2-(2,3-Dihydro-benzo[1,4]dioxin-5-yloxy)-ethyl]-1,2,3,6-tetrahydro-pyridin-4-yl}-6-fluoro-1H-indole`), InChIKey `MZVZZQMOBNGKQR-UHFFFAOYSA-N`
- **Canonical SMILES:** `Fc1ccc2c(C3=CCN(CCOc4cccc5c4OCCO5)CC3)c[nH]c2c1`
- **RDKit Descriptors:** MW = **394.45 g/mol** | ALogP = **4.25** | TPSA = **46.72 Å²** | HBD = **1** | HBA = **4** | RotB = **5** | Rings = **5** | Ro5 Violations = **0** | QED = **0.703**
- **Structural Alerts:** PAINS = `None (0)` | Brenk = `None (0)`

### 2. Human Clinical Trials, OpenFDA & PK / Cmax Evidence
- **ClinicalTrials.gov v2:** 0 registered human clinical trials (`hitCount = 0`).
- **OpenFDA Drug Labels:** 0 FDA-approved drug labels (`HTTP 404` / no matches).
- **EuropePMC Literature:** 0 indexed records matching `CHEMBL105204` or InChIKey `MZVZZQMOBNGKQR-UHFFFAOYSA-N`.
- **Human PK Parameters:** **0 human PK data** — `Cmax = N/A`, `Tmax = N/A`, `t1/2 = N/A`, `fu = N/A`, `%F = N/A`.

### 3. ChEMBL Bioactivity & Off-Target / Safety Signals
All 8 ChEMBL bioactivity records retrieved.

| Target (Organism) | Type | Value | pChEMBL | ChEMBL Doc / PMID | Assay Context |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Sodium-dependent serotonin transporter (Homo sapiens) | Ki | = 19.8 nM | 7.70 | `CHEMBL1135024` (`PMID:11814784`) | Affinity for HC Serotonin transporter determined in vitro by incubating compound and [3H]5-HT with hum... |
| Sodium-dependent serotonin transporter (Rattus norvegicus) | Ki | = 0.15 nM | 9.82 | `CHEMBL1135024` (`PMID:11814784`) | Affinity for RB Serotonin transporter was determined in vitro by incubating compound |
| 5-hydroxytryptamine receptor 1A (Homo sapiens) | Ki | = 83.6 nM | 7.08 | `CHEMBL1135024` (`PMID:11814784`) | In vitro binding affinity towards Human 5-hydroxytryptamine 1A receptor by the displacement of [3H]8-O... |
| 5-hydroxytryptamine receptor 1A (Homo sapiens) | Emax | = 53.0 | — | `CHEMBL1135024` (`PMID:11814784`) | Agonist activity at the 5-hydroxytryptamine 1A receptor was determined in vitro using a [35S]GTP-gamma-S, |
| 5-hydroxytryptamine receptor 1A (Homo sapiens) | IC50 | No value | — | `CHEMBL1135024` (`PMID:11814784`) | Antagonism at the 5-hydroxytryptamine 1A receptor determined in vitro using a [35S]GTP-gamma-S, No data |
| 5-hydroxytryptamine receptor 1A (Homo sapiens) | Emax | No value | — | `CHEMBL1135024` (`PMID:11814784`) | In vitro agonist activity at the 5-hydroxytryptamine 1A receptor; No data |
| 5-hydroxytryptamine receptor 1A (Homo sapiens) | IC50 | No value | — | `CHEMBL1135024` (`PMID:11814784`) | Antagonism at the 5-hydroxytryptamine 1A receptor was determined in vitro; No data |
| Adrenergic receptor alpha-1 (Rattus norvegicus) | Ki | = 4.1 nM | 8.39 | `CHEMBL1135024` (`PMID:11814784`) | In vitro binding affinity towards Alpha-1 adrenergic receptor was determined by the displacement of [3... |

### 4. Verdict Rationale (`PK_SAFETY_BLOCK`)
Zero human clinical trials (0 NCTs), zero OpenFDA labels, and zero human PK/Cmax/fu/%F data (0 EuropePMC hits). ChEMBL (`CHEMBL1135024`, `PMID:11814784`) demonstrates potent off-target binding across rat alpha-1 adrenergic (`Ki = 4.1 nM`, pChEMBL = 8.39), rat SERT (`Ki = 0.15 nM`, pChEMBL = 9.82), human SERT (`Ki = 19.8 nM`, pChEMBL = 7.70), and human 5-HT1A (`Ki = 83.6 nM`, partial agonist `Emax = 53%`), precluding safe chronic exposure.
