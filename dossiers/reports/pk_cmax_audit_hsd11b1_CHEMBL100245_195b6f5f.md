<!-- task_key=pk_cmax_audit:hsd11b1_CHEMBL100245 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: hsd11b1_CHEMBL100245 (`CHEMBL100245`)

- **Target:** `hsd11b1`
- **Verdict:** `PK_LOW_EXPOSURE`
- **Clinical / Regulatory Status:** `max_phase = None`, `oral = False`, ClinicalTrials.gov v2 = `0` studies, OpenFDA drug labels = `0`, PubChem PUG-View Pharmacokinetics = `None`.
- **Human PK Parameters:** `0` human PK studies, `Cmax = N/A (0 data)`, `fu = N/A (0 data)`, `%F = N/A (0 data)`.

### 1. Physicochemical & Structural Alert Profile (RDKit)
| Metric | Value |
| :--- | :--- |
| MW | 360.58 Da |
| ALogP | 5.62 |
| TPSA | 37.3 A^2 |
| HBD / HBA / RotB | 1 / 2 / 1 |
| Ro5 Violations | 1 (ALogP>5) |
| QED | 0.6586 |
| PAINS Alerts | None (0) |
| BRENK Alerts | None (0) |

### 2. ChEMBL & PubChem Bioactivity Evidence
- **PubChem:** `CID:11078915` (`assays total = 1`, `active = 0`).
- **Mus musculus** (Mus musculus, `CHEMBL375`): `Inhibition = 12.0 %` | `CHEMBL1146773` (PMID:15125973) — In vivo anti-inflammatory activity determined by inhibition of oxazolone-induced allergic contact dermatitis (ACD) in mouse up on tropical application

### 3. Literature & Clinical Cross-Check (EuropePMC / CT.gov / OpenFDA)
- **EuropePMC direct ID search (`"CHEMBL100245"`):** `0` hits.
- `PMID:15125973` (2004): Synthesis of dammarane-type triterpenoids with anti-inflammatory activity in vivo.

### 4. Verdict Rationale
Preclinical dammarane-type triterpenoid with 0 PAINS and 0 BRENK alerts, 0 human clinical trials, 0 FDA labels, and 0 human PK/Cmax/fu/%F data. ChEMBL records only 1 mouse in vivo topical assay (12.0% inhibition in oxazolone-induced ACD, CHEMBL375, CHEMBL1146773 / PMID:15125973). High lipophilicity (ALogP = 5.62, 1 Ro5 violation) and low polarity (TPSA = 37.30 A^2) indicate poor aqueous solubility and unverified systemic exposure.