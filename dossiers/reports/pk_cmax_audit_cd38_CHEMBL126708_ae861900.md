<!-- task_key=pk_cmax_audit:cd38_CHEMBL126708 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: cd38_CHEMBL126708 (`CHEMBL126708`)

- **Target:** `cd38`
- **Verdict:** `PK_LOW_EXPOSURE`
- **Clinical / Regulatory Status:** `max_phase = None`, `oral = False`, ClinicalTrials.gov v2 = `0` studies, OpenFDA drug labels = `0`, PubChem PUG-View Pharmacokinetics = `None`.
- **Human PK Parameters:** `0` human PK studies, `Cmax = N/A (0 data)`, `fu = N/A (0 data)`, `%F = N/A (0 data)`.

### 1. Physicochemical & Structural Alert Profile (RDKit)
| Metric | Value |
| :--- | :--- |
| MW | 475.65 Da |
| ALogP | 5.17 |
| TPSA | 54.45 A^2 |
| HBD / HBA / RotB | 0 / 3 / 4 |
| Ro5 Violations | 1 (ALogP>5) |
| QED | 0.6133 |
| PAINS Alerts | None (0) |
| BRENK Alerts | None (0) |

### 2. ChEMBL & PubChem Bioactivity Evidence
- **PubChem:** `CID:44351033` (`assays total = 7`, `active = 4`).
- **Oxytocin receptor** (Rattus norvegicus, `CHEMBL3996`): `IC50 = 8500.0 nM`, pChEMBL=5.07 | `CHEMBL1125325` (PMID:1331449) — Half-maximal inhibition of binding of [3H]oxytocin to OT receptor in rat uterine tissue
- **Vasopressin receptor** (Rattus norvegicus, `CHEMBL2096622`): `IC50 = 790.0 nM`, pChEMBL=6.10 | `CHEMBL1125325` (PMID:1331449) — Half-maximal inhibition of binding of [3H]vasopressin to vasopressin receptor 1 in rat liver
- **Vasopressin receptor** (Rattus norvegicus, `CHEMBL2096622`): `IC50 > 10000.0 nM` | `CHEMBL1125325` (PMID:1331449) — Half-maximal inhibition of binding of [3H]- vasopressin to the vasopressin receptor 2 in rat kidney

### 3. Literature & Clinical Cross-Check (EuropePMC / CT.gov / OpenFDA)
- **EuropePMC direct ID search (`"CHEMBL126708"`):** `0` hits.
- `PMID:1331449` (1992): Orally active, nonpeptide oxytocin antagonists.

### 4. Verdict Rationale
Preclinical spiroindenepiperidine camphorsulfonamide with 0 PAINS and 0 BRENK alerts, 0 human clinical trials, 0 FDA labels, and 0 human PK/Cmax/fu/%F data. ChEMBL records 3 rat binding assays (CHEMBL1125325 / PMID:1331449): rat V1 vasopressin receptor IC50 = 790.0 nM (pChEMBL = 6.10, AID:213759), rat oxytocin receptor IC50 = 8500.0 nM (pChEMBL = 5.07, AID:151812), and rat V2 IC50 > 10000.0 nM. High MW (475.65) and ALogP = 5.17 (1 Ro5) indicate low exposure/solubility risk.