<!-- task_key=pk_cmax_audit:cd38_CHEMBL108500 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: cd38_CHEMBL108500 (`CHEMBL108500`)

- **Target:** `cd38`
- **Verdict:** `PK_SAFETY_BLOCK`
- **Clinical / Regulatory Status:** `max_phase = None`, `oral = False`, ClinicalTrials.gov v2 = `0` studies, OpenFDA drug labels = `0`, PubChem PUG-View Pharmacokinetics = `None`.
- **Human PK Parameters:** `0` human PK studies, `Cmax = N/A (0 data)`, `fu = N/A (0 data)`, `%F = N/A (0 data)`.

### 1. Physicochemical & Structural Alert Profile (RDKit)
| Metric | Value |
| :--- | :--- |
| MW | 308.31 Da |
| ALogP | 3.05 |
| TPSA | 58.2 A^2 |
| HBD / HBA / RotB | 2 / 2 / 2 |
| Ro5 Violations | 0 |
| QED | 0.7149 |
| PAINS Alerts | None (0) |
| BRENK Alerts | Oxygen-nitrogen_single_bond |

### 2. ChEMBL & PubChem Bioactivity Evidence
- **PubChem:** `CID:259097` (`assays total = 9`, `active = 0`).
- **Human immunodeficiency virus type 1 integrase** (Human immunodeficiency virus 1, `CHEMBL3471`): `IC50 > 100000.0 nM` | `CHEMBL1131060` (PMID:9703465) — Inhibition of HIV-1 integrase enzyme at 3`- processing stage of DNA integration
- **Human immunodeficiency virus type 1 integrase** (Human immunodeficiency virus 1, `CHEMBL3471`): `IC50 > 100000.0 nM` | `CHEMBL1131060` (PMID:9703465) — Inhibitory concentration as 50% inhibition of HIV-1 integrase enzyme at strand transfer stage of DNA integration.

### 3. Literature & Clinical Cross-Check (EuropePMC / CT.gov / OpenFDA)
- **EuropePMC direct ID search (`"CHEMBL108500"`):** `0` hits.
- `PMID:9703465` (1998): Salicylhydrazine-containing inhibitors of HIV-1 integrase: implication for a selective chelation in the integrase active site.

### 4. Verdict Rationale
Carries RDKit BRENK toxicophore alert (`Oxygen-nitrogen_single_bond` matching the N-N diacylhydrazine/carbohydrazide linkage in N'-(2-fluorobenzoyl)naphthalene-1-carbohydrazide, CID:259097 / NSC88633). Diacylhydrazines/hydrazides carry known metabolic cleavage, hepatotoxicity, and genotoxicity liabilities. ChEMBL records only HIV-1 integrase inactivity (IC50 > 100000.0 nM, CHEMBL3471, CHEMBL1131060 / PMID:9703465), with 0 human PK/trials.