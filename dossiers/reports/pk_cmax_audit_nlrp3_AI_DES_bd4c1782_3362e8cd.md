<!-- task_key=pk_cmax_audit:nlrp3_AI_DES_bd4c1782 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: ETP-ISOX-03 (`nlrp3_AI_DES_bd4c1782`)

**Target:** `nlrp3` | **Phase:** AI Design | **Verdict:** `PK_LOW_EXPOSURE`

### 1. Human Clinical PK & Database Coverage
- **Human PK (Cmax, fu, %F, t1/2):** 0 measured human PK values.
- **ClinicalTrials.gov v2 / OpenFDA:** 0 trials; 0 FDA labels.
- **PubChem PUG-REST (InChIKey `IYWDXZHNISYCKI-UHFFFAOYSA-N`):** CID 0 (absent).
- **ChEMBL REST (>=70% similarity) & EuropePMC:** 0 ChEMBL hits >=70%; 0 EuropePMC hits for InChIKey.

### 2. RDKit Physicochemical & Structural Alert Profile
| Property | Value |
|---|---|
| MW | 437.5 g/mol |
| ALogP (MolLogP) | 6.7 |
| TPSA | 79.36 A^2 |
| HBD / HBA / RotB | 0 / 5 / 3 |
| Ro5 Violations | 1 |
| QED | 0.3562 |
| RDKit PAINS / Brenk | 0 (None) / 0 (None) |
| InChIKey | `IYWDXZHNISYCKI-UHFFFAOYSA-N` |

### 3. Exposure & Safety Interpretation
No PAINS or Brenk alerts and no ChEMBL bioactivity/toxicity records exist for `nlrp3_AI_DES_bd4c1782`. However, `ALogP = 6.7` (>5, 1 Ro5 violation), `HBD = 0`, and `QED = 0.3562` indicate high lipophilicity that typically drives poor aqueous dissolution, high plasma protein binding (low fu), and extensive CYP clearance, yielding low and unverified unbound systemic Cmax (`PK_LOW_EXPOSURE`).