<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL100599 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL100599 (`CHEMBL100599`)

**Target:** `15pgdh` (15-PGDH) | **Candidate:** `15pgdh_CHEMBL100599` | **Verdict:** **`PK_SAFETY_BLOCK`**

### 1. Identity & RDKit Physicochemical / Structural Profile
- **Identifiers:** ChEMBL `CHEMBL100599` (Pref. Name: `CHEMBL100599`, Type: Small molecule, Max Phase: `None`), PubChem CID `9798088` (`4-(4-Benzylpiperidin-1-yl)-1-(4-fluorophenyl)butan-1-ol`), InChIKey `CXYXHYOECWGCQT-UHFFFAOYSA-N`
- **Canonical SMILES:** `OC(CCCN1CCC(Cc2ccccc2)CC1)c1ccc(F)cc1`
- **RDKit Descriptors:** MW = **341.47 g/mol** | ALogP = **4.59** | TPSA = **23.47 Å²** | HBD = **1** | HBA = **2** | RotB = **7** | Rings = **3** | Ro5 Violations = **0** | QED = **0.7958**
- **Structural Alerts:** PAINS = `None (0)` | Brenk = `None (0)`

### 2. Human Clinical Trials, OpenFDA & PK / Cmax Evidence
- **ClinicalTrials.gov v2:** 0 registered human clinical trials (`hitCount = 0`).
- **OpenFDA Drug Labels:** 0 FDA-approved drug labels (`HTTP 404` / no matches).
- **EuropePMC Literature:** 0 indexed records matching `CHEMBL100599` or InChIKey `CXYXHYOECWGCQT-UHFFFAOYSA-N`.
- **Human PK Parameters:** **0 human PK data** — `Cmax = N/A`, `Tmax = N/A`, `t1/2 = N/A`, `fu = N/A`, `%F = N/A`.

### 3. ChEMBL Bioactivity & Off-Target / Safety Signals
All 5 ChEMBL bioactivity records retrieved.

| Target (Organism) | Type | Value | pChEMBL | ChEMBL Doc / PMID | Assay Context |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Unchecked (N/A) | ED50 | = 20.0 mg.kg-1 | — | `CHEMBL1129248` (`PMID:8709130`) | Inhibition of apomorphine-induced climbing behavior in mice, after intraperitoneal administration |
| Mus musculus (Mus musculus) | ED50 | > 200.0 mg.kg-1 | — | `CHEMBL1129248` (`PMID:8709130`) | Inhibition of apomorphine-induced climbing behavior in mice, after peroral administration |
| Mus musculus (Mus musculus) | ED50 | = 12.6 mg.kg-1 | — | `CHEMBL1129248` (`PMID:8709130`) | Inhibition of apomorphine-induced Hyperactivity in mice, after Intraperitoneal administration |
| Unchecked (N/A) | ED50 | > 200.0 mg.kg-1 | — | `CHEMBL1129248` (`PMID:8709130`) | Inhibition of apomorphine-induced hyperactivity in mice after peroral administration |
| Rattus norvegicus (Rattus norvegicus) | Inhibition | = 48.0 % | — | `CHEMBL1129248` (`PMID:8709130`) | Percent inhibition of apomorphine-induced stereotypy in rat after an intraperitoneal dose of 50 mg/kg |

### 4. Verdict Rationale (`PK_SAFETY_BLOCK`)
Zero human trials (0 NCTs), zero OpenFDA labels, and zero human PK/Cmax/fu/%F records (0 EuropePMC hits). In mice (`CHEMBL1129248`, `PMID:8709130`), IP administration causes potent central dopaminergic antagonism (apomorphine hyperactivity ED50 = 12.6 mg/kg IP; climbing ED50 = 20.0 mg/kg IP; rat stereotypy 48% inhibition at 50 mg/kg IP), while oral ED50 exceeds 200.0 mg/kg, indicating poor oral bioavailability/high first-pass clearance plus unacceptable CNS neuroleptic liability for chronic 15-PGDH inhibition.
