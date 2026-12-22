<!-- task_key=pk_cmax_audit:cd38_CHEMBL94579 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: cd38_CHEMBL94579 (`CHEMBL94579`)

- **Target:** `cd38`
- **Verdict:** `PK_SAFETY_BLOCK`
- **Clinical / Regulatory Status:** `max_phase = None`, `oral = False`, ClinicalTrials.gov v2 = `0` studies, OpenFDA drug labels = `0`, PubChem PUG-View Pharmacokinetics = `None`.
- **Human PK Parameters:** `0` human PK studies, `Cmax = N/A (0 data)`, `fu = N/A (0 data)`, `%F = N/A (0 data)`.

### 1. Physicochemical & Structural Alert Profile (RDKit)
| Metric | Value |
| :--- | :--- |
| MW | 411.55 Da |
| ALogP | 4.89 |
| TPSA | 45.98 A^2 |
| HBD / HBA / RotB | 1 / 3 / 7 |
| Ro5 Violations | 0 |
| QED | 0.6014 |
| PAINS Alerts | None (0) |
| BRENK Alerts | imine_1 |

### 2. ChEMBL & PubChem Bioactivity Evidence
- **PubChem:** `CID:44327928` (`assays total = 0`, `active = 0`).
- **C3a anaphylatoxin chemotactic receptor** (Homo sapiens, `CHEMBL4761`): `IC50 = 12550.0 nM`, pChEMBL=4.90 | `CHEMBL1133826` (PMID:11597407) — Inhibition of complement component 3a (C3a) binding to C3a receptor in human neutrophil based assay
- **Homo sapiens** (Homo sapiens, `CHEMBL372`): `IC50 = 3800.0 nM`, pChEMBL=5.42 | `CHEMBL1133826` (PMID:11597407) — Concentration required for 50% inhibition of binding against C3a receptor induced calcium mobilization in human neutrophil
- **Homo sapiens** (Homo sapiens, `CHEMBL372`): `Inhibition = 37.0 %` | `CHEMBL1133826` (PMID:11597407) — Percent inhibition against C3a receptor induced chemotaxis in human eosinophils at the dose of 25 uM

### 3. Literature & Clinical Cross-Check (EuropePMC / CT.gov / OpenFDA)
- **EuropePMC direct ID search (`"CHEMBL94579"`):** `0` hits.
- `PMID:11597407` (2001): Design, synthesis, and biological activity of diiminoisoindolines as complement component 3a antagonists.

### 4. Verdict Rationale
Carries RDKit BRENK reactive alert (`imine_1` matching the diiminoisoindoline exocyclic imine) alongside micromolar human complement C3a receptor antagonism in human neutrophils (calcium mobilization IC50 = 3800.0 nM, pChEMBL = 5.42; C3a binding IC50 = 12550.0 nM, pChEMBL = 4.90, CHEMBL4761) and 37.0% inhibition of human eosinophil chemotaxis at 25 uM (CHEMBL1133826 / PMID:11597407). Reactive imine liability + immune off-target; 0 human PK.