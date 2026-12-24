<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL105541 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL105541 (`CHEMBL105541`)

**Target:** `15pgdh` (15-PGDH) | **Candidate:** `15pgdh_CHEMBL105541` | **Verdict:** **`PK_SAFETY_BLOCK`**

### 1. Identity & RDKit Physicochemical / Structural Profile
- **Identifiers:** ChEMBL `CHEMBL105541` (Pref. Name: `CHEMBL105541`, Type: Small molecule, Max Phase: `None`), PubChem CID `17380564` (`2-{[3-(3-methylphenyl)-1,2,4-oxadiazol-5-yl]methyl}-1H-isoindole-1,3(2H)-dione`), InChIKey `KHTFHCGHCYYXED-UHFFFAOYSA-N`
- **Canonical SMILES:** `Cc1cccc(-c2noc(CN3C(=O)c4ccccc4C3=O)n2)c1`
- **RDKit Descriptors:** MW = **319.32 g/mol** | ALogP = **2.84** | TPSA = **76.3 Å²** | HBD = **0** | HBA = **5** | RotB = **3** | Rings = **4** | Ro5 Violations = **0** | QED = **0.6938**
- **Structural Alerts:** PAINS = `None (0)` | Brenk = `phthalimide`

### 2. Human Clinical Trials, OpenFDA & PK / Cmax Evidence
- **ClinicalTrials.gov v2:** 0 registered human clinical trials (`hitCount = 0`).
- **OpenFDA Drug Labels:** 0 FDA-approved drug labels (`HTTP 404` / no matches).
- **EuropePMC Literature:** 0 indexed records matching `CHEMBL105541` or InChIKey `KHTFHCGHCYYXED-UHFFFAOYSA-N`.
- **Human PK Parameters:** **0 human PK data** — `Cmax = N/A`, `Tmax = N/A`, `t1/2 = N/A`, `fu = N/A`, `%F = N/A`.

### 3. ChEMBL Bioactivity & Off-Target / Safety Signals
All 4 ChEMBL bioactivity records retrieved.

| Target (Organism) | Type | Value | pChEMBL | ChEMBL Doc / PMID | Assay Context |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Mus musculus (Mus musculus) | Inhibition | = 79.2 % | — | `CHEMBL1130654` (`PMID:9873678`) | Inhibition of acetic acid induced writhing in mice at dose of 6.25 mg/kg |
| Mus musculus (Mus musculus) | Inhibition | = 67.1 % | — | `CHEMBL1130654` (`PMID:9873678`) | Inhibition of acetic acid induced writhing in mice at dose of 3.12 mg/kg |
| Mus musculus (Mus musculus) | ID50 | = 2.9 | — | `CHEMBL1130654` (`PMID:9873678`) | Inhibition of acetic acid induced writhing in mice at dose of 3.12 mg/kg |
| Mus musculus (Mus musculus) | Inhibition | = 25.5 % | — | `CHEMBL1130654` (`PMID:9873678`) | Inhibition of acetic acid induced writhing in mice at dose of 1.56 mg/kg |

### 4. Verdict Rationale (`PK_SAFETY_BLOCK`)
Zero human clinical trials (0 NCTs), zero OpenFDA labels, and zero human PK/Cmax/fu/%F data (0 EuropePMC hits). RDKit flags a Brenk `phthalimide` structural alert, and ChEMBL in vivo assays (`CHEMBL1130654`, `PMID:9873678`) demonstrate potent systemic prostaglandin-suppressing analgesia in the mouse acetic-acid writhing test (`ID50 = 2.9 mg/kg`; 79.2% inhibition at 6.25 mg/kg, 67.1% at 3.12 mg/kg), directly opposing 15-PGDH inhibition's goal of elevating PGE2.
