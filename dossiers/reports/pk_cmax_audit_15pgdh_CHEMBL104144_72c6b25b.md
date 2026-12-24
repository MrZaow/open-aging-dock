<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL104144 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL104144 (`CHEMBL104144`)

**Target:** `15pgdh` (15-PGDH) | **Candidate:** `15pgdh_CHEMBL104144` | **Verdict:** **`PK_SAFETY_BLOCK`**

### 1. Identity & RDKit Physicochemical / Structural Profile
- **Identifiers:** ChEMBL `CHEMBL104144` (Pref. Name: `CHEMBL104144`, Type: Small molecule, Max Phase: `None`), PubChem CID `9929572` (`3-{1-[2-(2,3-Dihydro-benzo[1,4]dioxin-5-yloxy)-ethyl]-1,2,3,6-tetrahydro-pyridin-4-yl}-1H-indole`), InChIKey `VKJKMBSENXEVKF-UHFFFAOYSA-N`
- **Canonical SMILES:** `C1=C(c2c[nH]c3ccccc23)CCN(CCOc2cccc3c2OCCO3)C1`
- **RDKit Descriptors:** MW = **376.46 g/mol** | ALogP = **4.11** | TPSA = **46.72 Å²** | HBD = **1** | HBA = **4** | RotB = **5** | Rings = **5** | Ro5 Violations = **0** | QED = **0.7281**
- **Structural Alerts:** PAINS = `None (0)` | Brenk = `None (0)`

### 2. Human Clinical Trials, OpenFDA & PK / Cmax Evidence
- **ClinicalTrials.gov v2:** 0 registered human clinical trials (`hitCount = 0`).
- **OpenFDA Drug Labels:** 0 FDA-approved drug labels (`HTTP 404` / no matches).
- **EuropePMC Literature:** 0 indexed records matching `CHEMBL104144` or InChIKey `VKJKMBSENXEVKF-UHFFFAOYSA-N`.
- **Human PK Parameters:** **0 human PK data** — `Cmax = N/A`, `Tmax = N/A`, `t1/2 = N/A`, `fu = N/A`, `%F = N/A`.

### 3. ChEMBL Bioactivity & Off-Target / Safety Signals
All 8 ChEMBL bioactivity records retrieved.

| Target (Organism) | Type | Value | pChEMBL | ChEMBL Doc / PMID | Assay Context |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Sodium-dependent serotonin transporter (Homo sapiens) | Ki | = 45.0 nM | 7.35 | `CHEMBL1135024` (`PMID:11814784`) | Affinity for HC Serotonin transporter determined in vitro by incubating compound and [3H]5-HT with hum... |
| Sodium-dependent serotonin transporter (Rattus norvegicus) | Ki | = 0.17 nM | 9.77 | `CHEMBL1135024` (`PMID:11814784`) | Affinity for RB Serotonin transporter was determined in vitro by incubating compound |
| 5-hydroxytryptamine receptor 1A (Homo sapiens) | Ki | = 78.3 nM | 7.11 | `CHEMBL1135024` (`PMID:11814784`) | In vitro binding affinity towards Human 5-hydroxytryptamine 1A receptor by the displacement of [3H]8-O... |
| 5-hydroxytryptamine receptor 1A (Homo sapiens) | Emax | = 21.0 | — | `CHEMBL1135024` (`PMID:11814784`) | Agonist activity at the 5-hydroxytryptamine 1A receptor was determined in vitro using a [35S]GTP-gamma-S, |
| 5-hydroxytryptamine receptor 1A (Homo sapiens) | IC50 | = 222.0 nM | 6.65 | `CHEMBL1135024` (`PMID:11814784`) | Antagonism of 5-hydroxytryptamine 1A receptor was determined in vitro using a [35S]GTP-gamma-S, |
| 5-hydroxytryptamine receptor 1A (Homo sapiens) | Emax | = 0.0 | — | `CHEMBL1135024` (`PMID:11814784`) | In vitro agonist activity at the 5-hydroxytryptamine 1A receptor |
| 5-hydroxytryptamine receptor 1A (Homo sapiens) | IC50 | = 115.0 nM | 6.94 | `CHEMBL1135024` (`PMID:11814784`) | Antagonism of 5-hydroxytryptamine 1A receptor determined in vitro |
| Adrenergic receptor alpha-1 (Rattus norvegicus) | Ki | = 4.7 nM | 8.33 | `CHEMBL1135024` (`PMID:11814784`) | In vitro binding affinity towards Alpha-1 adrenergic receptor was determined by the displacement of [3... |

### 4. Verdict Rationale (`PK_SAFETY_BLOCK`)
Zero human clinical trials (0 NCTs), zero OpenFDA labels, and zero human PK/Cmax/fu/%F data (0 EuropePMC hits). ChEMBL (`CHEMBL1135024`, `PMID:11814784`) documents sub-100 nM triple monoaminergic off-target engagement: rat alpha-1 adrenergic `Ki = 4.7 nM` (pChEMBL = 8.33), rat SERT `Ki = 0.17 nM` (pChEMBL = 9.77), human SERT `Ki = 45.0 nM` (pChEMBL = 7.35), and human 5-HT1A `Ki = 78.3 nM` (antagonist `IC50 = 115–222 nM`), presenting severe orthostatic hypotension, fall, and serotonergic toxicity risks.
