<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL105390 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL105390 (`CHEMBL105390`)

**Target:** `15pgdh` (15-PGDH) | **Candidate:** `15pgdh_CHEMBL105390` | **Verdict:** **`PK_SAFETY_BLOCK`**

### 1. Identity & RDKit Physicochemical / Structural Profile
- **Identifiers:** ChEMBL `CHEMBL105390` (Pref. Name: `CHEMBL105390`, Type: Small molecule, Max Phase: `None`), PubChem CID `10111229` (`3-{1-[2-(2,3-Dihydro-benzo[1,4]dioxin-5-yloxy)-ethyl]-1,2,3,6-tetrahydro-pyridin-4-yl}-5-fluoro-1H-indole`), InChIKey `ZNNDRZJROWILKJ-UHFFFAOYSA-N`
- **Canonical SMILES:** `Fc1ccc2[nH]cc(C3=CCN(CCOc4cccc5c4OCCO5)CC3)c2c1`
- **RDKit Descriptors:** MW = **394.45 g/mol** | ALogP = **4.25** | TPSA = **46.72 Å²** | HBD = **1** | HBA = **4** | RotB = **5** | Rings = **5** | Ro5 Violations = **0** | QED = **0.703**
- **Structural Alerts:** PAINS = `None (0)` | Brenk = `None (0)`

### 2. Human Clinical Trials, OpenFDA & PK / Cmax Evidence
- **ClinicalTrials.gov v2:** 0 registered human clinical trials (`hitCount = 0`).
- **OpenFDA Drug Labels:** 0 FDA-approved drug labels (`HTTP 404` / no matches).
- **EuropePMC Literature:** 0 indexed records matching `CHEMBL105390` or InChIKey `ZNNDRZJROWILKJ-UHFFFAOYSA-N`.
- **Human PK Parameters:** **0 human PK data** — `Cmax = N/A`, `Tmax = N/A`, `t1/2 = N/A`, `fu = N/A`, `%F = N/A`.

### 3. ChEMBL Bioactivity & Off-Target / Safety Signals
All 8 ChEMBL bioactivity records retrieved.

| Target (Organism) | Type | Value | pChEMBL | ChEMBL Doc / PMID | Assay Context |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Sodium-dependent serotonin transporter (Homo sapiens) | Ki | = 46.9 nM | 7.33 | `CHEMBL1135024` (`PMID:11814784`) | Affinity for HC Serotonin transporter determined in vitro by incubating compound and [3H]5-HT with hum... |
| Sodium-dependent serotonin transporter (Rattus norvegicus) | Ki | = 1.17 nM | 8.93 | `CHEMBL1135024` (`PMID:11814784`) | Affinity for RB Serotonin transporter was determined in vitro by incubating compound |
| 5-hydroxytryptamine receptor 1A (Homo sapiens) | Ki | = 83.3 nM | 7.08 | `CHEMBL1135024` (`PMID:11814784`) | In vitro binding affinity towards Human 5-hydroxytryptamine 1A receptor by the displacement of [3H]8-O... |
| 5-hydroxytryptamine receptor 1A (Homo sapiens) | Emax | = 11.0 | — | `CHEMBL1135024` (`PMID:11814784`) | Agonist activity at the 5-hydroxytryptamine 1A receptor was determined in vitro using a [35S]GTP-gamma-S, |
| 5-hydroxytryptamine receptor 1A (Homo sapiens) | IC50 | = 684.0 nM | 6.17 | `CHEMBL1135024` (`PMID:11814784`) | Antagonism of 5-hydroxytryptamine 1A receptor was determined in vitro using a [35S]GTP-gamma-S, |
| 5-hydroxytryptamine receptor 1A (Homo sapiens) | Emax | = 0.0 | — | `CHEMBL1135024` (`PMID:11814784`) | In vitro agonist activity at the 5-hydroxytryptamine 1A receptor |
| 5-hydroxytryptamine receptor 1A (Homo sapiens) | IC50 | = 1036.0 nM | 5.99 | `CHEMBL1135024` (`PMID:11814784`) | Antagonism of 5-hydroxytryptamine 1A receptor determined in vitro |
| Adrenergic receptor alpha-1 (Rattus norvegicus) | Ki | = 30.0 nM | 7.52 | `CHEMBL1135024` (`PMID:11814784`) | In vitro binding affinity towards Alpha-1 adrenergic receptor was determined by the displacement of [3... |

### 4. Verdict Rationale (`PK_SAFETY_BLOCK`)
Zero human clinical trials (0 NCTs), zero OpenFDA labels, and zero human PK/Cmax/fu/%F data (0 EuropePMC hits). ChEMBL (`CHEMBL1135024`, `PMID:11814784`) reports potent monoaminergic off-target affinities: rat SERT (`Ki = 1.17 nM`, pChEMBL = 8.93), rat alpha-1 adrenergic (`Ki = 30.0 nM`, pChEMBL = 7.52), human SERT (`Ki = 46.9 nM`, pChEMBL = 7.33), and human 5-HT1A (`Ki = 83.3 nM`, antagonist `IC50 = 684–1,036 nM`), creating severe autonomic, orthostatic, and serotonergic safety risks.
