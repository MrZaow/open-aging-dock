<!-- task_key=pk_cmax_audit:15pgdh_AI_PERI_05 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: AI_PERI_05 (para-CONH2 oxindole) (`15pgdh_AI_PERI_05`)

**Target:** `15pgdh` | **Phase:** AI De Novo | **Verdict:** `PK_SAFETY_BLOCK`

### 1. Human Clinical PK & Database Coverage
- **Human PK (Cmax, fu, %F, t1/2):** 0 measured human PK values.
- **ClinicalTrials.gov v2 / OpenFDA:** 0 trials; 0 FDA labels.
- **PubChem PUG-REST (InChIKey `SKRFKCFQPYTMFO-UHFFFAOYSA-N`):** CID 0 (absent); 0 EuropePMC hits for InChIKey.
- **ChEMBL REST (>=70% similarity):** 1 analog `CHEMBL114823` (77.05% similarity).

### 2. RDKit Physicochemical & Structural Alert Profile
| Property | Value |
|---|---|
| MW | 401.51 g/mol |
| ALogP (MolLogP) | 2.98 |
| TPSA | 75.43 A^2 |
| HBD / HBA / RotB | 2 / 3 / 5 |
| Ro5 Violations | 0 |
| QED | 0.7566 |
| RDKit PAINS / Brenk | 0 (None) / 1 (triple_bond) |
| InChIKey | `SKRFKCFQPYTMFO-UHFFFAOYSA-N` |

### 3. Off-Target & Structural Alert Findings
- **RDKit Brenk Alert:** `triple_bond` (internal alkyne reactivity/metabolic liability).
- **ChEMBL Neighbor Pharmacology (`CHEMBL114823`, doc `CHEMBL1133639`, `PMID:10978188`):** Human `Glutamate receptor ionotropic, NMDA 1` `IC50 = 320.0 nM` (other assays in doc: 52,000 nM and >100,000 nM). The retained basic piperidine + propargyl-oxindole scaffold mirrors the `PMID:10978188` NR1A/2B NMDA antagonist series.

### 4. Verdict Rationale
Although Ro5-compliant (0 violations, QED 0.7566), the direct RDKit Brenk `triple_bond` alert combined with 77.05% similarity to a 320.0 nM human NMDA1 antagonist (`CHEMBL114823`) constitutes a clear off-target/reactive block (`PK_SAFETY_BLOCK`).