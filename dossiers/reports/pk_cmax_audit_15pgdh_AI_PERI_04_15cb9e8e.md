<!-- task_key=pk_cmax_audit:15pgdh_AI_PERI_04 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: AI_PERI_04 (para-COOH oxindole) (`15pgdh_AI_PERI_04`)

**Target:** `15pgdh` | **Phase:** AI De Novo | **Verdict:** `PK_SAFETY_BLOCK`

### 1. Human Clinical PK & Database Coverage
- **Human PK (Cmax, fu, %F, t1/2):** 0 measured human PK values.
- **ClinicalTrials.gov v2 / OpenFDA:** 0 trials; 0 FDA labels.
- **PubChem PUG-REST (InChIKey `ZEZYZTOOMIEFJG-UHFFFAOYSA-N`):** CID 0 (absent); 0 EuropePMC hits for InChIKey.
- **ChEMBL REST (>=70% similarity):** 1 analog `CHEMBL114823` (81.36% similarity).

### 2. RDKit Physicochemical & Structural Alert Profile
| Property | Value |
|---|---|
| MW | 402.49 g/mol |
| ALogP (MolLogP) | 3.58 |
| TPSA | 69.64 A^2 |
| HBD / HBA / RotB | 2 / 3 / 5 |
| Ro5 Violations | 0 |
| QED | 0.7504 |
| RDKit PAINS / Brenk | 0 (None) / 1 (triple_bond) |
| InChIKey | `ZEZYZTOOMIEFJG-UHFFFAOYSA-N` |

### 3. Off-Target & Structural Alert Findings
- **RDKit Brenk Alert:** `triple_bond` (internal alkyne metabolic/reactive liability).
- **ChEMBL Neighbor Pharmacology (`CHEMBL114823`, doc `CHEMBL1133639`, `PMID:10978188`):** Human `Glutamate receptor ionotropic, NMDA 1` `IC50 = 320.0 nM` (alongside 52,000 nM and >100,000 nM readouts in the same document). `PMID:10978188` establishes that 1-(heteroarylalkynyl)-4-benzylpiperidines act as potent NR1A/2B NMDA receptor antagonists with CNS activity in 6-OHDA rats.

### 4. Verdict Rationale
Despite passing Ro5 (0 violations, QED 0.7504), the direct RDKit Brenk `triple_bond` alert and 81.36% scaffold conservation with a 320.0 nM human NMDA1 antagonist (`CHEMBL114823`) pose an unmitigated CNS off-target and alkyne liability (`PK_SAFETY_BLOCK`).