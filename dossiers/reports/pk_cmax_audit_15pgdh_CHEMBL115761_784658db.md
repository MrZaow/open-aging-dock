<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL115761 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL115761 (`CHEMBL115761`)

- **Target:** `15pgdh`
- **Verdict:** `PK_SAFETY_BLOCK`
- **Clinical / Regulatory Status:** `max_phase = None`, `oral = False`, ClinicalTrials.gov v2 = `0` studies, OpenFDA drug labels = `0`, PubChem PUG-View Pharmacokinetics = `None`.
- **Human PK Parameters:** `0` human PK studies, `Cmax = N/A (0 data)`, `fu = N/A (0 data)`, `%F = N/A (0 data)`.

### 1. Physicochemical & Structural Alert Profile (RDKit)
| Metric | Value |
| :--- | :--- |
| MW | 330.44 Da |
| ALogP | 3.26 |
| TPSA | 44.81 A^2 |
| HBD / HBA / RotB | 1 / 3 / 3 |
| Ro5 Violations | 0 |
| QED | 0.7498 |
| PAINS Alerts | None (0) |
| BRENK Alerts | triple_bond |

### 2. ChEMBL & PubChem Bioactivity Evidence
- **PubChem:** `CID:10640185` (`assays total = 3`, `active = 1`).
- **Glutamate receptor ionotropic, NMDA 1** (Homo sapiens, `CHEMBL2015`): `IC50 > 100000.0 nM` | `CHEMBL1133639` (PMID:10978188) — Concentration required for 50% Inhibition of responses at cloned NR1A/2A NMDA expressed in Xenopus oocytes
- **Glutamate receptor ionotropic, NMDA 1** (Homo sapiens, `CHEMBL2015`): `IC50 = 420.0 nM`, pChEMBL=6.38 | `CHEMBL1133639` (PMID:10978188) — Concentration required for 50% Inhibition of responses at cloned NR1A/2AB NMDA expressed in Xenopus oocytes
- **Glutamate receptor ionotropic, NMDA 1** (Homo sapiens, `CHEMBL2015`): `IC50 > 100000.0 nM` | `CHEMBL1133639` (PMID:10978188) — Concentration required for 50% Inhibition of responses at cloned NR1A/2C NMDA expressed in Xenopus oocytes

### 3. Literature & Clinical Cross-Check (EuropePMC / CT.gov / OpenFDA)
- **EuropePMC direct ID search (`"CHEMBL115761"`):** `0` hits.
- `PMID:10978188` (2000): Subtype-selective N-methyl-D-aspartate receptor antagonists: synthesis and biological evaluation of 1-(heteroarylalkynyl)-4-benzylpiperidines.

### 4. Verdict Rationale
Carries RDKit BRENK structural alert (`triple_bond` internal alkyne/propargylamine motif) combined with sub-micromolar human CNS off-target antagonism at cloned NMDA NR1A/2B receptors (CHEMBL2015: IC50 = 420.0 nM, pChEMBL = 6.38; PubChem AID:143243 AC = 0.42 uM; CHEMBL1133639 / PMID:10978188; NR1A/2A and NR1A/2C IC50 > 100000.0 nM). Low TPSA (44.81 A^2) and basic 4-benzylpiperidine predict CNS penetration and neurotoxicity risk.