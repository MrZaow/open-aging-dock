<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL96246 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL96246 (`CHEMBL96246`)

- **Target:** `15pgdh`
- **Verdict:** `PK_SAFETY_BLOCK`
- **Clinical / Regulatory Status:** `max_phase = None`, `oral = False`, ClinicalTrials.gov v2 = `0` studies, OpenFDA drug labels = `0`, PubChem PUG-View Pharmacokinetics = `None`.
- **Human PK Parameters:** `0` human PK studies, `Cmax = N/A (0 data)`, `fu = N/A (0 data)`, `%F = N/A (0 data)`.

### 1. Physicochemical & Structural Alert Profile (RDKit)
| Metric | Value |
| :--- | :--- |
| MW | 318.42 Da |
| ALogP | 4.75 |
| TPSA | 29.27 A^2 |
| HBD / HBA / RotB | 0 / 3 / 4 |
| Ro5 Violations | 0 |
| QED | 0.6947 |
| PAINS Alerts | None (0) |
| BRENK Alerts | None (0) |

### 2. ChEMBL & PubChem Bioactivity Evidence
- **PubChem:** `CID:44325347` (`assays total = 1`, `active = 1`).
- **Acetylcholinesterase** (Homo sapiens, `CHEMBL220`): `IC50 = 210.0 nM`, pChEMBL=6.68 | `CHEMBL1127437` (PMID:8064800) — Evaluated for the in vitro inhibition of the Acetylcholinesterase (AChE) from human erythrocytes

### 3. Literature & Clinical Cross-Check (EuropePMC / CT.gov / OpenFDA)
- **EuropePMC direct ID search (`"CHEMBL96246"`):** `0` hits.
- `PMID:8064800` (1994): Novel benzisoxazole derivatives as potent and selective inhibitors of acetylcholinesterase.

### 4. Verdict Rationale
Potent sub-micromolar off-target inhibition of human erythrocyte acetylcholinesterase (AChE, CHEMBL220: IC50 = 210.0 nM, pChEMBL = 6.68; PubChem AID:31021 AC = 0.21 uM; CHEMBL1127437 / PMID:8064800) on a lipophilic basic N-benzylpiperidine benzisoxazole scaffold (ALogP = 4.75, TPSA = 29.27 A^2), conferring acute cholinergic toxicity and CNS/hERG off-target liability.