<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL104201 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL104201 (`CHEMBL104201`)

**Target:** `15pgdh` (15-PGDH) | **Candidate:** `15pgdh_CHEMBL104201` | **Verdict:** **`PK_SAFETY_BLOCK`**

### 1. Identity & RDKit Physicochemical / Structural Profile
- **Identifiers:** ChEMBL `CHEMBL104201` (Pref. Name: `CHEMBL104201`, Type: Small molecule, Max Phase: `None`), PubChem CID `44336571` (`2-[1-(1-Benzyl-piperidin-4-yl)-1H-pyrrol-3-ylmethylene]-malononitrile`), InChIKey `BUGYAANIQPCORQ-UHFFFAOYSA-N`
- **Canonical SMILES:** `N#CC(C#N)=Cc1ccn(C2CCN(Cc3ccccc3)CC2)c1`
- **RDKit Descriptors:** MW = **316.41 g/mol** | ALogP = **3.76** | TPSA = **55.75 Å²** | HBD = **0** | HBA = **3** | RotB = **4** | Rings = **3** | Ro5 Violations = **0** | QED = **0.8071**
- **Structural Alerts:** PAINS = `None (0)` | Brenk = `conjugated_nitrile_group`

### 2. Human Clinical Trials, OpenFDA & PK / Cmax Evidence
- **ClinicalTrials.gov v2:** 0 registered human clinical trials (`hitCount = 0`).
- **OpenFDA Drug Labels:** 0 FDA-approved drug labels (`HTTP 404` / no matches).
- **EuropePMC Literature:** 0 indexed records matching `CHEMBL104201` or InChIKey `BUGYAANIQPCORQ-UHFFFAOYSA-N`.
- **Human PK Parameters:** **0 human PK data** — `Cmax = N/A`, `Tmax = N/A`, `t1/2 = N/A`, `fu = N/A`, `%F = N/A`.

### 3. ChEMBL Bioactivity & Off-Target / Safety Signals
All 5 ChEMBL bioactivity records retrieved.

| Target (Organism) | Type | Value | pChEMBL | ChEMBL Doc / PMID | Assay Context |
| :--- | :--- | :--- | :--- | :--- | :--- |
| D(1A) dopamine receptor (Bos taurus) | Ki | = 14000.0 nM | 4.85 | `CHEMBL1131871` (`PMID:10560741`) | Displacement of [3H]SCH-23390 from bovine striatal membrane Dopamine receptor D1 |
| D(2) dopamine receptor (Homo sapiens) | Ki | = 13000.0 nM | 4.89 | `CHEMBL1131871` (`PMID:10560741`) | Displacement of [3H]spiperone from human Dopamine receptor D2L expressed in CHO cells |
| D(2) dopamine receptor (Homo sapiens) | Ki | = 18000.0 nM | 4.75 | `CHEMBL1131871` (`PMID:10560741`) | Displacement of [3H]spiperone from human Dopamine receptor D2S expressed in CHO cells |
| D(3) dopamine receptor (Homo sapiens) | Ki | = 7000.0 nM | 5.16 | `CHEMBL1131871` (`PMID:10560741`) | Displacement of [3H]spiperone from human Dopamine receptor D3 expressed in CHO cells |
| D(4) dopamine receptor (Homo sapiens) | Ki | = 230.0 nM | 6.64 | `CHEMBL1131871` (`PMID:10560741`) | Displacement of [3H]spiperone from human Dopamine receptor D4.4 expressed in CHO cells |

### 4. Verdict Rationale (`PK_SAFETY_BLOCK`)
Zero human clinical trials (0 NCTs), zero OpenFDA labels, and zero human PK/Cmax/fu/%F data (0 EuropePMC hits). RDKit flags a reactive Brenk `conjugated_nitrile_group` (electrophilic ylidene-malononitrile Michael acceptor prone to non-specific thiol alkylation, metabolic instability, and assay interference), compounded by human D4 dopamine receptor affinity (`Ki = 230.0 nM`, pChEMBL = 6.64; `CHEMBL1131871`, `PMID:10560741`).
