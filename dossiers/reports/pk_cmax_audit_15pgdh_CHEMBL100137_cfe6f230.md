<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL100137 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL100137 (`CHEMBL100137`)

**Target:** `15pgdh` (15-PGDH) | **Candidate:** `15pgdh_CHEMBL100137` | **Verdict:** **`PK_SAFETY_BLOCK`**

### 1. Identity & RDKit Physicochemical / Structural Profile
- **Identifiers:** ChEMBL `CHEMBL100137` (Pref. Name: `CHEMBL100137`, Type: Small molecule, Max Phase: `None`), PubChem CID `10832179` (`1-(4-Fluorophenyl)-4-[4-[(4-fluorophenyl)methyl]piperidin-1-yl]butan-1-one`), InChIKey `RAXXCOSHERWCGK-UHFFFAOYSA-N`
- **Canonical SMILES:** `O=C(CCCN1CCC(Cc2ccc(F)cc2)CC1)c1ccc(F)cc1`
- **RDKit Descriptors:** MW = **357.44 g/mol** | ALogP = **4.88** | TPSA = **20.31 Å²** | HBD = **0** | HBA = **2** | RotB = **7** | Rings = **3** | Ro5 Violations = **0** | QED = **0.6582**
- **Structural Alerts:** PAINS = `None (0)` | Brenk = `None (0)`

### 2. Human Clinical Trials, OpenFDA & PK / Cmax Evidence
- **ClinicalTrials.gov v2:** 0 registered human clinical trials (`hitCount = 0`).
- **OpenFDA Drug Labels:** 0 FDA-approved drug labels (`HTTP 404` / no matches).
- **EuropePMC Literature:** 0 indexed records matching `CHEMBL100137` or InChIKey `RAXXCOSHERWCGK-UHFFFAOYSA-N`.
- **Human PK Parameters:** **0 human PK data** — `Cmax = N/A`, `Tmax = N/A`, `t1/2 = N/A`, `fu = N/A`, `%F = N/A`.

### 3. ChEMBL Bioactivity & Off-Target / Safety Signals
All 5 ChEMBL bioactivity records retrieved.

| Target (Organism) | Type | Value | pChEMBL | ChEMBL Doc / PMID | Assay Context |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Unchecked (N/A) | ED50 | = 6.6 mg.kg-1 | — | `CHEMBL1129248` (`PMID:8709130`) | Inhibition of apomorphine-induced climbing behavior in mice, after Intraperitoneal administration |
| Mus musculus (Mus musculus) | ED50 | = 23.0 mg.kg-1 | — | `CHEMBL1129248` (`PMID:8709130`) | Inhibition of apomorphine-induced climbing behavior in mice, after peroral administration |
| Mus musculus (Mus musculus) | ED50 | = 4.7 mg.kg-1 | — | `CHEMBL1129248` (`PMID:8709130`) | Inhibition of apomorphine-induced Hyperactivity in mice, after Intraperitoneal administration |
| Unchecked (N/A) | ED50 | = 13.7 mg.kg-1 | — | `CHEMBL1129248` (`PMID:8709130`) | Inhibition of apomorphine-induced hyperactivity in mice after peroral administration |
| Rattus norvegicus (Rattus norvegicus) | Inhibition | = 25.0 % | — | `CHEMBL1129248` (`PMID:8709130`) | Percent inhibition of apomorphine-induced stereotypy in rat after an intraperitoneal dose of 50 mg/kg |

### 4. Verdict Rationale (`PK_SAFETY_BLOCK`)
No human clinical trials (0 NCTs), no OpenFDA drug labels (0), and no human PK parameters (Cmax, Tmax, t1/2, fu, %F = N/A; 0 EuropePMC hits). Preclinical in vivo pharmacology (`CHEMBL1129248`, `PMID:8709130`) demonstrates oral and intraperitoneal CNS penetration with potent dopamine-receptor antagonism (mouse apomorphine hyperactivity ED50 = 4.7 mg/kg IP, 13.7 mg/kg PO; climbing ED50 = 6.6 mg/kg IP, 23.0 mg/kg PO), consistent with low TPSA (20.31 Å²) and high lipophilicity (ALogP = 4.88). Chronic 15-PGDH dosing is blocked by central neuroleptic/extrapyramidal toxicity liability.
