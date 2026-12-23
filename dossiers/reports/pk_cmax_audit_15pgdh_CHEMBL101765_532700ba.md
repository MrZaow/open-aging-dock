<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL101765 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL101765 (`CHEMBL101765`)

**Target:** `15pgdh` (15-PGDH) | **Candidate:** `15pgdh_CHEMBL101765` | **Verdict:** **`PK_SAFETY_BLOCK`**

### 1. Identity & RDKit Physicochemical / Structural Profile
- **Identifiers:** ChEMBL `CHEMBL101765` (Pref. Name: `CHEMBL101765`, Type: Small molecule, Max Phase: `None`), PubChem CID `44330864` (`N-[2-[3-(trifluoromethyl)phenyl]ethyl]naphthalen-2-amine`), InChIKey `KTGNQSQIXJRDIJ-UHFFFAOYSA-N`
- **Canonical SMILES:** `FC(F)(F)c1cccc(CCNc2ccc3ccccc3c2)c1`
- **RDKit Descriptors:** MW = **315.34 g/mol** | ALogP = **5.51** | TPSA = **12.03 Å²** | HBD = **1** | HBA = **1** | RotB = **4** | Rings = **3** | Ro5 Violations = **1** | QED = **0.6688**
- **Structural Alerts:** PAINS = `None (0)` | Brenk = `None (0)`

### 2. Human Clinical Trials, OpenFDA & PK / Cmax Evidence
- **ClinicalTrials.gov v2:** 0 registered human clinical trials (`hitCount = 0`).
- **OpenFDA Drug Labels:** 0 FDA-approved drug labels (`HTTP 404` / no matches).
- **EuropePMC Literature:** 0 indexed records matching `CHEMBL101765` or InChIKey `KTGNQSQIXJRDIJ-UHFFFAOYSA-N`.
- **Human PK Parameters:** **0 human PK data** — `Cmax = N/A`, `Tmax = N/A`, `t1/2 = N/A`, `fu = N/A`, `%F = N/A`.

### 3. ChEMBL Bioactivity & Off-Target / Safety Signals
All 11 ChEMBL bioactivity records retrieved.

| Target (Organism) | Type | Value | pChEMBL | ChEMBL Doc / PMID | Assay Context |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Haemophilus influenzae (Haemophilus influenzae) | MIC | = 4.0 ug.mL-1 | — | `CHEMBL1133840` (`PMID:11677129`) | Evaluated for its antibacterial activity against Haemophilus influenzae 30063 |
| Escherichia coli (Escherichia coli) | MIC | > 128.0 ug.mL-1 | — | `CHEMBL1133840` (`PMID:11677129`) | Evaluated for its antibacterial activity against Escherichia coli UC 6674 |
| Klebsiella pneumoniae (Klebsiella pneumoniae) | MIC | > 128.0 ug.mL-1 | — | `CHEMBL1133840` (`PMID:11677129`) | Evaluated for its antibacterial activity against Klebsiella pneumoniae UC 12081 |
| Pseudomonas aeruginosa (Pseudomonas aeruginosa) | MIC | > 128.0 ug.mL-1 | — | `CHEMBL1133840` (`PMID:11677129`) | Evaluated for its antibacterial activity against Pseudomonas aeruginosa UC 6676 |
| Staphylococcus aureus (Staphylococcus aureus) | MIC | = 4.0 ug.mL-1 | — | `CHEMBL1133840` (`PMID:11677129`) | Evaluated for its antibacterial activity against Staphylococcus aureus UC 9218 |
| Enterococcus faecalis (Enterococcus faecalis) | MIC | > 1.0 ug.mL-1 | — | `CHEMBL1133840` (`PMID:11677129`) | Evaluated for its antibacterial activity against Enterococcus faecalis UC 9217 |
| Staphylococcus epidermidis (Staphylococcus epidermidis) | MIC | = 2.0 ug.mL-1 | — | `CHEMBL1133840` (`PMID:11677129`) | Evaluated for its antibacterial activity against Staphylococcus epidermidis UC 12084 |
| Streptococcus pneumoniae (Streptococcus pneumoniae) | MIC | = 2.0 ug.mL-1 | — | `CHEMBL1133840` (`PMID:11677129`) | Evaluated for its antibacterial activity against Streptococcus pneumoniae UC 9912 |
| Staphylococcus aureus (Staphylococcus aureus) | MIC | = 4.0 ug.mL-1 | — | `CHEMBL1133840` (`PMID:11677129`) | Antibacterial activity against Staphylococcus aureus UC 9218 in the presence of 0% serum |
| Staphylococcus aureus (Staphylococcus aureus) | MIC | = 32.0 ug.mL-1 | — | `CHEMBL1133840` (`PMID:11677129`) | Antibacterial activity against Staphylococcus aureus UC 9218 in the presence of 5% serum |
| Staphylococcus aureus (Staphylococcus aureus) | MIC | = 64.0 ug.mL-1 | — | `CHEMBL1133840` (`PMID:11677129`) | Antibacterial activity against Staphylococcus aureus UC 9218 in the presence of 10% serum |

### 4. Verdict Rationale (`PK_SAFETY_BLOCK`)
Zero human clinical trials (0 NCTs), zero OpenFDA labels, and zero human PK/Cmax/fu/%F data (0 EuropePMC hits). Physicochemically, it violates Lipinski Ro5 (ALogP = 5.51 > 5) with minimal polar surface area (TPSA = 12.03 Å²). ChEMBL bioassays (`CHEMBL1133840`, `PMID:11677129`) show potent Gram-positive antibacterial activity (MIC = 2.0 µg/mL on *S. epidermidis* and *S. pneumoniae*; 4.0 µg/mL on *S. aureus* and *H. influenzae*) and a 16-fold potency loss in 10% serum (MIC shifting from 4.0 to 64.0 µg/mL), signaling severe plasma protein binding, membrane-disruption hazard, and microbiome disruption.
