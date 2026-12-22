<!-- task_key=pk_cmax_audit:cd38_CHEMBL95326 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: cd38_CHEMBL95326 (`CHEMBL95326`)

- **Target:** `cd38`
- **Verdict:** `PK_SAFETY_BLOCK`
- **Clinical / Regulatory Status:** `max_phase = None`, `oral = False`, ClinicalTrials.gov v2 = `0` studies, OpenFDA drug labels = `0`, PubChem PUG-View Pharmacokinetics = `None`.
- **Human PK Parameters:** `0` human PK studies, `Cmax = N/A (0 data)`, `fu = N/A (0 data)`, `%F = N/A (0 data)`.

### 1. Physicochemical & Structural Alert Profile (RDKit)
| Metric | Value |
| :--- | :--- |
| MW | 386.46 Da |
| ALogP | 5.22 |
| TPSA | 15.27 A^2 |
| HBD / HBA / RotB | 1 / 2 / 0 |
| Ro5 Violations | 1 (ALogP>5) |
| QED | 0.6675 |
| PAINS Alerts | None (0) |
| BRENK Alerts | None (0) |

### 2. ChEMBL & PubChem Bioactivity Evidence
- **PubChem:** `CID:44329379` (`assays total = 3`, `active = 0`).
- **D283 Med** (Homo sapiens, `CHEMBL614476`): `LC50 = 17000.0 nM` | `CHEMBL1131267` (PMID:9873641) — Compound was evaluated for cytotoxicity against human medulloblastoma (D283 Med) cell line
- **A 172** (Homo sapiens, `CHEMBL614512`): `LC50 = 20000.0 nM` | `CHEMBL1131267` (PMID:9873641) — Compound was evaluated for cytotoxicity against human glioblastoma (A172) cell line
- **T98G** (Homo sapiens, `CHEMBL614775`): `LC50 = 13000.0 nM` | `CHEMBL1131267` (PMID:9873641) — Compound was evaluated for cytotoxicity against human glioblastoma (T98G) cell line

### 3. Literature & Clinical Cross-Check (EuropePMC / CT.gov / OpenFDA)
- **EuropePMC direct ID search (`"CHEMBL95326"`):** `0` hits.
- `PMID:9873641` (1998): Diastereoselective synthesis of octahydro-14H-benzo[g]quinolino-[2,3-a]quinolidines. Improved cytotoxic activity against human brain tumor cell lines as a result of the increased rigidity of the molecular backbone.

### 4. Verdict Rationale
Preclinical rigid octahydro-benzo[g]quinolino[2,3-a]quinolidine derivative with direct cytotoxicity across three human brain tumor cell lines in ChEMBL (CHEMBL1131267 / PMID:9873641): T98G glioblastoma LC50 = 13000.0 nM (CHEMBL614775), D283 Med medulloblastoma LC50 = 17000.0 nM (CHEMBL614476), and A 172 glioblastoma LC50 = 20000.0 nM (CHEMBL614512). Very low TPSA (15.27 A^2) and high lipophilicity (ALogP = 5.22, 1 Ro5) indicate CNS accumulation and cytotoxic risk.