<!-- task_key=pk_cmax_audit:cd38_CHEMBL114671 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: cd38_CHEMBL114671 (`CHEMBL114671`)

- **Target:** `cd38`
- **Verdict:** `PK_SAFETY_BLOCK`
- **Clinical / Regulatory Status:** `max_phase = None`, `oral = False`, ClinicalTrials.gov v2 = `0` studies, OpenFDA drug labels = `0`, PubChem PUG-View Pharmacokinetics = `None`.
- **Human PK Parameters:** `0` human PK studies, `Cmax = N/A (0 data)`, `fu = N/A (0 data)`, `%F = N/A (0 data)`.

### 1. Physicochemical & Structural Alert Profile (RDKit)
| Metric | Value |
| :--- | :--- |
| MW | 354.8 Da |
| ALogP | 3.51 |
| TPSA | 86.88 A^2 |
| HBD / HBA / RotB | 3 / 4 / 2 |
| Ro5 Violations | 0 |
| QED | 0.6145 |
| PAINS Alerts | None (0) |
| BRENK Alerts | phthalimide |

### 2. ChEMBL & PubChem Bioactivity Evidence
- **PubChem:** `CID:11078754` (`assays total = 1`, `active = 0`).
- **Tyrosine-protein kinase Lck** (Homo sapiens, `CHEMBL258`): `IC50 > 40000.0 nM` | `CHEMBL1135526` (PMID:12139450) — Inhibitory activity against recombinant human p56 Lck tyrosine kinase

### 3. Literature & Clinical Cross-Check (EuropePMC / CT.gov / OpenFDA)
- **EuropePMC direct ID search (`"CHEMBL114671"`):** `0` hits.
- `PMID:12139450` (2002): Discovery of 2-phenylamino-imidazo[4,5-h]isoquinolin-9-ones: a new class of inhibitors of lck kinase.

### 4. Verdict Rationale
Carries RDKit BRENK structural alert (`phthalimide` matching the cyclic isoquinoline-7,9-dione imide moiety). ChEMBL records only 1 bioactivity: human Lck tyrosine kinase IC50 > 40000.0 nM (CHEMBL258, CHEMBL1135526 / PMID:12139450). Phthalimide/cyclic imide reactive/teratogenicity-class structural alert with 0 human safety, hERG, or PK/Cmax/fu/%F data.