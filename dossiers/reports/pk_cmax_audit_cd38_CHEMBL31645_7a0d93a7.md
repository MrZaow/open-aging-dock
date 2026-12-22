<!-- task_key=pk_cmax_audit:cd38_CHEMBL31645 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: cd38_CHEMBL31645 (`CHEMBL31645`)

- **Target:** `cd38`
- **Verdict:** `PK_LOW_EXPOSURE`
- **Clinical / Regulatory Status:** `max_phase = None`, `oral = False`, ClinicalTrials.gov v2 = `0` studies, OpenFDA drug labels = `0`, PubChem PUG-View Pharmacokinetics = `None`.
- **Human PK Parameters:** `0` human PK studies, `Cmax = N/A (0 data)`, `fu = N/A (0 data)`, `%F = N/A (0 data)`.

### 1. Physicochemical & Structural Alert Profile (RDKit)
| Metric | Value |
| :--- | :--- |
| MW | 376.42 Da |
| ALogP | 3.32 |
| TPSA | 78.53 A^2 |
| HBD / HBA / RotB | 1 / 4 / 2 |
| Ro5 Violations | 0 |
| QED | 0.7441 |
| PAINS Alerts | None (0) |
| BRENK Alerts | None (0) |

### 2. ChEMBL & PubChem Bioactivity Evidence
- **PubChem:** `CID:44279260` (`assays total = 1`, `active = 1`).
- **Oxytocin receptor** (Homo sapiens, `CHEMBL2049`): `Ki = 794.33 nM`, pChEMBL=6.10 | `CHEMBL1135944` (PMID:11992786) — Ability to displace [3H]oxytocin from human OT receptor (hOT)

### 3. Literature & Clinical Cross-Check (EuropePMC / CT.gov / OpenFDA)
- **EuropePMC direct ID search (`"CHEMBL31645"`):** `0` hits.
- `PMID:11992786` (2002): Identification of potent and selective oxytocin antagonists. Part 1: indole and benzofuran derivatives.

### 4. Verdict Rationale
Preclinical 7-azaindole-benzoxazinone with 0 PAINS and 0 BRENK alerts and 0 Ro5 violations, but 0 human clinical trials, 0 FDA labels, and 0 human PK/Cmax/fu/%F data. ChEMBL records only 1 bioactivity: moderate human oxytocin receptor (CHEMBL2049) displacement Ki = 794.33 nM (pChEMBL = 6.10; PubChem AID:151808 AC = 0.79433 uM; CHEMBL1135944 / PMID:11992786). No cytotoxicity or reactive alerts exist; systemic human PK remains uncharacterized.