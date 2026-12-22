<!-- task_key=pk_cmax_audit:nlrp3_AI_DES_3c89bdab | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: INDAZOLE-ACID (`nlrp3_AI_DES_3c89bdab`)

**Target:** `nlrp3` | **Phase:** AI Design | **Verdict:** `PK_LOW_EXPOSURE`

### 1. Human Clinical PK & Database Coverage
- **Human PK (Cmax, fu, %F, t1/2):** 0 measured human PK values.
- **ClinicalTrials.gov v2 / OpenFDA:** 0 trials; 0 FDA labels.
- **PubChem PUG-REST (InChIKey `YEZKHRGYWQOWOF-UHFFFAOYSA-N`):** CID 0 (absent).
- **ChEMBL REST (>=70% similarity) & EuropePMC:** 0 ChEMBL hits >=70%; 0 EuropePMC hits for InChIKey.

### 2. RDKit Physicochemical & Structural Alert Profile
| Property | Value |
|---|---|
| MW | 332.33 g/mol |
| ALogP (MolLogP) | 4.53 |
| TPSA | 55.12 A^2 |
| HBD / HBA / RotB | 1 / 2 / 3 |
| Ro5 Violations | 0 |
| QED | 0.5995 |
| RDKit PAINS / Brenk | 0 (None) / 0 (None) |
| InChIKey | `YEZKHRGYWQOWOF-UHFFFAOYSA-N` |

### 3. Exposure & Safety Interpretation
No PAINS or Brenk alerts and no ChEMBL off-target/toxicity data were found. While Ro5 compliant (MW 332.33, ALogP 4.53, 0 violations, QED 0.5995), an aromatic carboxylic acid with `ALogP = 4.53` commonly exhibits high albumin binding (low fu) and acyl-glucuronidation liability. Without any measured PK, %F, or Cmax data, free systemic exposure is unverified (`PK_LOW_EXPOSURE`).