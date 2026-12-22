<!-- task_key=pk_cmax_audit:cd38_CHEMBL116479 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: cd38_CHEMBL116479 (`CHEMBL116479`)

- **Target:** `cd38`
- **Verdict:** `PK_LOW_EXPOSURE`
- **Clinical / Regulatory Status:** `max_phase = None`, `oral = False`, ClinicalTrials.gov v2 = `0` studies, OpenFDA drug labels = `0`, PubChem PUG-View Pharmacokinetics = `None`.
- **Human PK Parameters:** `0` human PK studies, `Cmax = N/A (0 data)`, `fu = N/A (0 data)`, `%F = N/A (0 data)`.

### 1. Physicochemical & Structural Alert Profile (RDKit)
| Metric | Value |
| :--- | :--- |
| MW | 334.44 Da |
| ALogP | 4.98 |
| TPSA | 41.99 A^2 |
| HBD / HBA / RotB | 1 / 3 / 2 |
| Ro5 Violations | 0 |
| QED | 0.718 |
| PAINS Alerts | None (0) |
| BRENK Alerts | None (0) |

### 2. ChEMBL & PubChem Bioactivity Evidence
- **PubChem:** `CID:10472078` (`assays total = 1`, `active = 0`).
- **Homo sapiens** (Homo sapiens, `CHEMBL372`): `IC50 (no numeric value; NE/NT)` | `CHEMBL1128742` (PMID:7830278) — In vitro inhibitory activity against superoxide production from human neutrophils stimulated with f-MLP; NE indicates no effect

### 3. Literature & Clinical Cross-Check (EuropePMC / CT.gov / OpenFDA)
- **EuropePMC direct ID search (`"CHEMBL116479"`):** `0` hits.
- `PMID:7830278` (1995): Novel thiazole derivatives as inhibitors of superoxide production by human neutrophils: synthesis and structure-activity relationships.

### 4. Verdict Rationale
Preclinical phenylthiazole-dihydroquinolinone with 0 PAINS and 0 BRENK structural alerts and 0 Ro5 violations (though borderline high lipophilicity ALogP = 4.98 and low TPSA = 41.99 A^2). ChEMBL records only 1 assay: no effect (NE) on superoxide production in human neutrophils (CHEMBL372, CHEMBL1128742 / PMID:7830278). Zero human clinical trials, 0 FDA labels, and 0 human PK/Cmax/fu/%F data.