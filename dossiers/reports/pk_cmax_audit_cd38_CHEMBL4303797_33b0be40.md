<!-- task_key=pk_cmax_audit:cd38_CHEMBL4303797 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: cd38_CHEMBL4303797 (`CHEMBL4303797`)

- **Target:** `cd38`
- **Verdict:** `PK_LOW_EXPOSURE`
- **Clinical / Regulatory Status:** `max_phase = None`, `oral = False`, ClinicalTrials.gov v2 = `0` studies, OpenFDA drug labels = `0`, PubChem PUG-View Pharmacokinetics = `None`.
- **Human PK Parameters:** `0` human PK studies, `Cmax = N/A (0 data)`, `fu = N/A (0 data)`, `%F = N/A (0 data)`.

### 1. Physicochemical & Structural Alert Profile (RDKit)
| Metric | Value |
| :--- | :--- |
| MW | 430.92 Da |
| ALogP | 2.97 |
| TPSA | 84.3 A^2 |
| HBD / HBA / RotB | 1 / 4 / 4 |
| Ro5 Violations | 0 |
| QED | 0.6892 |
| PAINS Alerts | None (0) |
| BRENK Alerts | None (0) |

### 2. ChEMBL & PubChem Bioactivity Evidence
- **PubChem:** `CID:76312691` (`assays total = 0`, `active = 0`).
- **0 bioactivity records** in ChEMBL REST (`activity.json` returned `total_count = 0`).

### 3. Literature & Clinical Cross-Check (EuropePMC / CT.gov / OpenFDA)
- **EuropePMC direct ID search (`"CHEMBL4303797"`):** `0` hits.
- 0 ChEMBL-linked PubMed records; 0 hits in EuropePMC for `CHEMBL4303797`.

### 4. Verdict Rationale
Unannotated ChEMBL catalog molecule (CID:76312691) with 0 PAINS and 0 BRENK structural alerts and 0 Ro5 violations, but 0 bioactivity records in ChEMBL, 0 PubChem bioassays, 0 EuropePMC publications, 0 clinical trials, 0 FDA labels, and 0 human PK/Cmax/fu/%F measurements. Without any in vitro ADME or in vivo PK data, systemic exposure is entirely unestablished.