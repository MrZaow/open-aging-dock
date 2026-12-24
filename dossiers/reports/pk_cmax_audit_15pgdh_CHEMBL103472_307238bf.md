<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL103472 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL103472 (`CHEMBL103472`)

**Target:** `15pgdh` (15-PGDH) | **Candidate:** `15pgdh_CHEMBL103472` | **Verdict:** **`PK_SAFETY_BLOCK`**

### 1. Identity & RDKit Physicochemical / Structural Profile
- **Identifiers:** ChEMBL `CHEMBL103472` (Pref. Name: `CHEMBL103472`, Type: Small molecule, Max Phase: `None`), PubChem CID `10761098` (`4-{2-[4-(4-Methyl-benzyl)-piperidin-1-yl]-ethoxy}-phenol`), InChIKey `DVCPCUJMFMTNPA-UHFFFAOYSA-N`
- **Canonical SMILES:** `Cc1ccc(CC2CCN(CCOc3ccc(O)cc3)CC2)cc1`
- **RDKit Descriptors:** MW = **325.45 g/mol** | ALogP = **4.03** | TPSA = **32.7 Å²** | HBD = **1** | HBA = **3** | RotB = **6** | Rings = **3** | Ro5 Violations = **0** | QED = **0.8701**
- **Structural Alerts:** PAINS = `None (0)` | Brenk = `None (0)`

### 2. Human Clinical Trials, OpenFDA & PK / Cmax Evidence
- **ClinicalTrials.gov v2:** 0 registered human clinical trials (`hitCount = 0`).
- **OpenFDA Drug Labels:** 0 FDA-approved drug labels (`HTTP 404` / no matches).
- **EuropePMC Literature:** 0 indexed records matching `CHEMBL103472` or InChIKey `DVCPCUJMFMTNPA-UHFFFAOYSA-N`.
- **Human PK Parameters:** **0 human PK data** — `Cmax = N/A`, `Tmax = N/A`, `t1/2 = N/A`, `fu = N/A`, `%F = N/A`.

### 3. ChEMBL Bioactivity & Off-Target / Safety Signals
All 6 ChEMBL bioactivity records retrieved.

| Target (Organism) | Type | Value | pChEMBL | ChEMBL Doc / PMID | Assay Context |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Glutamate NMDA receptor; Grin1/Grin2a (Rattus norvegicus) | IC50 | > 100000.0 nM | — | `CHEMBL1132328` (`PMID:10425109`) | In vitro inhibitory concentration against NMDA responses at cloned NR1A/2A receptors expressed in Xeno... |
| Glutamate NMDA receptor; Grin1/Grin2b (Rattus norvegicus) | IC50 | = 28.0 nM | 7.55 | `CHEMBL1132328` (`PMID:10425109`) | In vitro inhibitory concentration against NMDA responses at NR1A/2B receptors expressed in Xenopus ooc... |
| Glutamate NMDA receptor; Grin1/Grin2c (Rattus norvegicus) | IC50 | > 100000.0 nM | — | `CHEMBL1132328` (`PMID:10425109`) | In vitro inhibitory concentration against NMDA responses at NR1A/2C receptors expressed in Xenopus ooc... |
| Adrenergic receptor alpha-1 (Rattus norvegicus) | IC50 | = 1800.0 nM | 5.75 | `CHEMBL1132328` (`PMID:10425109`) | Affinity for alpha-1 adrenergic receptor in rat was determined by [3H]- prazosin binding assay |
| Rattus (Rattus) | Inhibition | = 67.0 % | — | `CHEMBL1132328` (`PMID:10425109`) | Inhibition of voltage -gated K+ currents was measured by whole cell voltage clamp recordings from diss... |
| Mus musculus (Mus musculus) | ED50 | = 0.7 mg.kg-1 | — | `CHEMBL1132328` (`PMID:10425109`) | ED50 value was calculated by mouse electric shock assay (MES).  |

### 4. Verdict Rationale (`PK_SAFETY_BLOCK`)
Zero human clinical trials (0 NCTs), zero OpenFDA labels, and zero human PK/Cmax/fu/%F data (0 EuropePMC hits). ChEMBL (`CHEMBL1132328`, `PMID:10425109`) reveals potent CNS and ion-channel liabilities: rat NMDA Grin1/Grin2b (NR2B) `IC50 = 28.0 nM` (pChEMBL = 7.55, >3500x over NR2A/NR2C), 67.0% inhibition of neuronal voltage-gated K+ currents, alpha-1 adrenergic binding (`IC50 = 1,800 nM`), and sub-mg/kg in vivo mouse electroshock CNS activity (`ED50 = 0.7 mg/kg`).
