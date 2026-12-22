<!-- task_key=pk_cmax_audit:15pgdh_AI_DES_7760a512 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: BZI-PHENOXY-ACID (`15pgdh_AI_DES_7760a512`)

**Target:** `15pgdh` | **Phase:** AI Design | **Verdict:** `PK_LOW_EXPOSURE`

### 1. Human Clinical PK & Database Coverage
- **Human PK (Cmax, fu, %F, t1/2):** 0 measured human PK values.
- **ClinicalTrials.gov v2 / OpenFDA:** 0 trials; 0 FDA labels.
- **PubChem PUG-REST (InChIKey `XIJFUQAMATUXKP-UHFFFAOYSA-N`):** CID 0 (absent).
- **ChEMBL REST (>=70% similarity) & EuropePMC:** 0 ChEMBL hits >=70%; 0 EuropePMC hits for InChIKey.

### 2. RDKit Physicochemical & Structural Alert Profile
| Property | Value |
|---|---|
| MW | 395.42 g/mol |
| ALogP (MolLogP) | 2.66 |
| TPSA | 104.89 A^2 |
| HBD / HBA / RotB | 2 / 5 / 4 |
| Ro5 Violations | 0 |
| QED | 0.7037 |
| RDKit PAINS / Brenk | 0 (None) / 0 (None) |
| InChIKey | `XIJFUQAMATUXKP-UHFFFAOYSA-N` |

### 3. Exposure & Safety Interpretation
RDKit flags 0 PAINS and 0 Brenk alerts, and physicochemical properties are balanced (MW 395.42, ALogP 2.66, 0 Ro5 violations, QED 0.7037), though `TPSA = 104.89 A^2` with a carboxylic acid may restrict passive membrane permeation and promote glucuronidation/renal clearance. Absent any wet-lab ADME, bioavailability (%F), or human Cmax data, target exposure cannot be assumed (`PK_LOW_EXPOSURE`).