<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL114667 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL114667 (`CHEMBL114667`)

- **Target:** `15pgdh`
- **Verdict:** `PK_SAFETY_BLOCK`
- **Clinical / Regulatory Status:** `max_phase = None`, `oral = False`, ClinicalTrials.gov v2 = `0` studies, OpenFDA drug labels = `0`, PubChem PUG-View Pharmacokinetics = `None`.
- **Human PK Parameters:** `0` human PK studies, `Cmax = N/A (0 data)`, `fu = N/A (0 data)`, `%F = N/A (0 data)`.

### 1. Physicochemical & Structural Alert Profile (RDKit)
| Metric | Value |
| :--- | :--- |
| MW | 359.47 Da |
| ALogP | 3.59 |
| TPSA | 41.29 A^2 |
| HBD / HBA / RotB | 1 / 3 / 3 |
| Ro5 Violations | 0 |
| QED | 0.7269 |
| PAINS Alerts | None (0) |
| BRENK Alerts | triple_bond |

### 2. ChEMBL & PubChem Bioactivity Evidence
- **PubChem:** `CID:10737190` (`assays total = 4`, `active = 2`).
- **Glutamate receptor ionotropic, NMDA 2C** (Rattus norvegicus, `CHEMBL401`): `IC50 = 98.0 nM`, pChEMBL=7.01 | `CHEMBL1133639` (PMID:10978188) — Concentration required for 50% Inhibition of responses at cloned NR1A/2B NMDA expressed in Xenopus oocytes
- **Glutamate receptor ionotropic, NMDA 1** (Homo sapiens, `CHEMBL2015`): `IC50 > 100000.0 nM` | `CHEMBL1133639` (PMID:10978188) — Concentration required for 50% Inhibition of responses at cloned NR1A/2C NMDA expressed in Xenopus oocytes
- **Glutamate receptor ionotropic, NMDA 2C** (Rattus norvegicus, `CHEMBL401`): `NT (no numeric value; NE/NT)` | `CHEMBL1133639` (PMID:10978188) — Concentration required for 50% Inhibition of responses at cloned NR1A/2A NMDA expressed in Xenopus oocytes;NT denotes Not tested

### 3. Literature & Clinical Cross-Check (EuropePMC / CT.gov / OpenFDA)
- **EuropePMC direct ID search (`"CHEMBL114667"`):** `0` hits.
- `PMID:10978188` (2000): Subtype-selective N-methyl-D-aspartate receptor antagonists: synthesis and biological evaluation of 1-(heteroarylalkynyl)-4-benzylpiperidines.

### 4. Verdict Rationale
Carries RDKit BRENK structural alert (`triple_bond` internal alkyne/propargylamine motif) and exhibits potent nanomolar CNS off-target antagonism at cloned NR1A/2B NMDA receptors (IC50 = 98.0 nM, pChEMBL = 7.01, annotated under CHEMBL401 in ChEMBL / PubChem AID:143244 AC = 0.098 uM; CHEMBL1133639 / PMID:10978188; NR1A/2C IC50 > 100000.0 nM). Potent <100 nM NMDA blockade with low TPSA (41.29 A^2) poses severe CNS off-target toxicity.