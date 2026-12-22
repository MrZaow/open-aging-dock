<!-- task_key=pk_cmax_audit:cd38_CHEMBL59756 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: cd38_CHEMBL59756 (`CHEMBL59756`)

- **Target:** `cd38`
- **Verdict:** `PK_SAFETY_BLOCK`
- **Clinical / Regulatory Status:** `max_phase = None`, `oral = False`, ClinicalTrials.gov v2 = `0` studies, OpenFDA drug labels = `0`, PubChem PUG-View Pharmacokinetics = `None`.
- **Human PK Parameters:** `0` human PK studies, `Cmax = N/A (0 data)`, `fu = N/A (0 data)`, `%F = N/A (0 data)`.

### 1. Physicochemical & Structural Alert Profile (RDKit)
| Metric | Value |
| :--- | :--- |
| MW | 394.43 Da |
| ALogP | 3.36 |
| TPSA | 75.19 A^2 |
| HBD / HBA / RotB | 1 / 5 / 3 |
| Ro5 Violations | 0 |
| QED | 0.6915 |
| PAINS Alerts | None (0) |
| BRENK Alerts | beta-keto/anhydride |

### 2. ChEMBL & PubChem Bioactivity Evidence
- **PubChem:** `CID:14783942` (`assays total = 3`, `active = 2`).
- **Cyclooxygenase** (Rattus norvegicus, `CHEMBL2095157`): `IC50 = 5000.0 nM`, pChEMBL=5.30 | `CHEMBL1125134` (PMID:2113951) — In vitro inhibition of Prostaglandin G/H synthase pathway in rat basophilic leukemia (RBL-1) cells
- **Polyunsaturated fatty acid 5-lipoxygenase** (Rattus norvegicus, `CHEMBL312`): `IC50 = 17000.0 nM`, pChEMBL=4.77 | `CHEMBL1125134` (PMID:2113951) — In vitro inhibition of 5-lipoxygenase pathway in rat basophilic leukemia (RBL-1) cells

### 3. Literature & Clinical Cross-Check (EuropePMC / CT.gov / OpenFDA)
- **EuropePMC direct ID search (`"CHEMBL59756"`):** `0` hits.
- `PMID:2113951` (1990): 1,2-Dihydro-1-oxopyrrolo[3,2,1-kl]phenothiazine-2-carboxamides and congeners, dual cyclooxygenase/5-lipoxygenase inhibitors with antiinflammatory activity.

### 4. Verdict Rationale
Carries RDKit BRENK reactive structural alert (`beta-keto/anhydride` matching the 2-oxo-pyrroloquinoline-1-carboxamide 1,3-dicarbonyl motif) and exhibits dual inhibition of rat cyclooxygenase (COX, CHEMBL2095157: IC50 = 5000.0 nM, pChEMBL = 5.30; PubChem AID:160880 AC = 5 uM) and 5-lipoxygenase (5-LOX, CHEMBL312: IC50 = 17000.0 nM, pChEMBL = 4.77) in RBL-1 cells (CHEMBL1125134 / PMID:2113951). Reactive beta-keto alert + COX/5-LOX off-target; 0 human PK.