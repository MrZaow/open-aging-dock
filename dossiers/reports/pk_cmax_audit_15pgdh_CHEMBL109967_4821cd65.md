<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL109967 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL109967 (`CHEMBL109967`)

- **Target:** `15pgdh`
- **Verdict:** `PK_SAFETY_BLOCK`
- **Clinical / Regulatory Status:** `max_phase = None`, `oral = False`, ClinicalTrials.gov v2 = `0` studies, OpenFDA drug labels = `0`, PubChem PUG-View Pharmacokinetics = `None`.
- **Human PK Parameters:** `0` human PK studies, `Cmax = N/A (0 data)`, `fu = N/A (0 data)`, `%F = N/A (0 data)`.

### 1. Physicochemical & Structural Alert Profile (RDKit)
| Metric | Value |
| :--- | :--- |
| MW | 354.43 Da |
| ALogP | 2.91 |
| TPSA | 68.29 A^2 |
| HBD / HBA / RotB | 1 / 5 / 4 |
| Ro5 Violations | 0 |
| QED | 0.9143 |
| PAINS Alerts | None (0) |
| BRENK Alerts | thioester |

### 2. ChEMBL & PubChem Bioactivity Evidence
- **PubChem:** `CID:14891567` (`assays total = 7`, `active = 0`).
- **Unchecked** (None, `CHEMBL612545`): `2-DG uptake stimulation = 0.76` | `CHEMBL1125908` (PMID:1992133) — In vitro stimulation of 2-Deoxyglucose uptake in L6 myocytes from rat skeletal myoblasts at a concentration of 3 uM
- **Unchecked** (None, `CHEMBL612545`): `2-DG uptake stimulation = 0.96` | `CHEMBL1125908` (PMID:1992133) — In vitro stimulation of 2-Deoxyglucose uptake in L6 myocytes from rat skeletal myoblasts at a concentration of 10 uM
- **Unchecked** (None, `CHEMBL612545`): `2-DG uptake stimulation = 0.96` | `CHEMBL1125908` (PMID:1992133) — In vitro stimulation of 2-Deoxyglucose uptake in L6 myocytes from rat skeletal myoblasts at a concentration of 30 uM
- **3T3-L1** (Mus musculus, `CHEMBL614510`): `GT fold stimulation = 1.48` | `CHEMBL1125908` (PMID:1992133) — In vitro fold stimulation of glucose transporter protein in 3T3-L1 adipocytes at a concentration of 10 uM
- **3T3-L1** (Mus musculus, `CHEMBL614510`): `GT fold stimulation = 1.42` | `CHEMBL1125908` (PMID:1992133) — In vitro fold stimulation of glucose transporter protein in 3T3-L1 adipocytes at a concentration of 30 uM
- **Mus musculus** (Mus musculus, `CHEMBL375`): `Glucose normalisation = 74.0 %` | `CHEMBL1125908` (PMID:1992133) — In vivo percent glucose normalization in mice at a concentration of 25 mg/kg
- **Mus musculus** (Mus musculus, `CHEMBL375`): `Glucose normalisation = 49.0 %` | `CHEMBL1125908` (PMID:1992133) — Compound was evaluated for in vivo for % glucose normalization in mice at a concentration of 10 mg/kg.

### 3. Literature & Clinical Cross-Check (EuropePMC / CT.gov / OpenFDA)
- **EuropePMC direct ID search (`"CHEMBL109967"`):** `0` hits.
- `PMID:1992133` (1991): Substituted dihydrobenzopyran and dihydrobenzofuran thiazolidine-2,4-diones as hypoglycemic agents.

### 4. Verdict Rationale
Carries RDKit BRENK structural alert (`thioester` matching the thiazolidine-2,4-dione [TZD] ring) and acts as a conformationally restricted ciglitazone analogue with in vivo hypoglycemic off-target pharmacology in mice (49.0% glucose normalization at 10 mg/kg and 74.0% at 25 mg/kg, CHEMBL375; 2-DG uptake stimulation 0.76-0.96 at 3-30 uM in L6 myocytes; GLUT stimulation 1.42-1.48 in 3T3-L1 adipocytes; CHEMBL1125908 / PMID:1992133). TZD/BRENK thioester alert and metabolic off-target liability block unvalidated chronic dosing; 0 human PK.