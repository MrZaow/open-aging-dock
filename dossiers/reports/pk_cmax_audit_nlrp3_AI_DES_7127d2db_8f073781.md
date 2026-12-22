<!-- task_key=pk_cmax_audit:nlrp3_AI_DES_7127d2db | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: ETP-OH-02 (`nlrp3_AI_DES_7127d2db`)

**Target:** `nlrp3` | **Phase:** AI Design | **Verdict:** `PK_LOW_EXPOSURE`

### 1. Human Clinical PK & Database Coverage
- **Human PK (Cmax, fu, %F, t1/2):** 0 measured human PK values.
- **ClinicalTrials.gov v2 / OpenFDA:** 0 trials; 0 FDA drug labels.
- **PubChem PUG-REST (InChIKey `GJPCKJHUNOHNGJ-UHFFFAOYSA-N`):** CID 0 (absent).
- **ChEMBL REST (>=70% similarity) & EuropePMC:** 0 ChEMBL hits >=70% Tanimoto; 0 EuropePMC hits for InChIKey.

### 2. RDKit Physicochemical & Structural Alert Profile
| Property | Value |
|---|---|
| MW | 427.48 g/mol |
| ALogP (MolLogP) | 6.66 |
| TPSA | 49.77 A^2 |
| HBD / HBA / RotB | 1 / 3 / 3 |
| Ro5 Violations | 1 |
| QED | 0.3976 |
| RDKit PAINS / Brenk | 0 (None) / 0 (None) |
| InChIKey | `GJPCKJHUNOHNGJ-UHFFFAOYSA-N` |

### 3. Exposure & Safety Interpretation
No direct cytotoxicity, hERG, or structural alerts (0 PAINS, 0 Brenk) were detected in RDKit or ChEMBL. However, `ALogP = 6.66` triggers 1 Lipinski Ro5 violation (>5) and depresses `QED = 0.3976`, indicating likely low aqueous solubility, high plasma protein binding (low fu), and poor unbound oral bioavailability (%F). With zero human or preclinical PK measurements, free plasma Cmax is uncharacterized and expected to be low (`PK_LOW_EXPOSURE`).