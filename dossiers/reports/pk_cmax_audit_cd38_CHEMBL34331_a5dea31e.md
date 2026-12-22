<!-- task_key=pk_cmax_audit:cd38_CHEMBL34331 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: cd38_CHEMBL34331 (`CHEMBL34331`)

- **Target:** `cd38`
- **Verdict:** `PK_SAFETY_BLOCK`
- **Clinical / Regulatory Status:** `max_phase = None`, `oral = False`, ClinicalTrials.gov v2 = `0` studies, OpenFDA drug labels = `0`, PubChem PUG-View Pharmacokinetics = `None`.
- **Human PK Parameters:** `0` human PK studies, `Cmax = N/A (0 data)`, `fu = N/A (0 data)`, `%F = N/A (0 data)`.

### 1. Physicochemical & Structural Alert Profile (RDKit)
| Metric | Value |
| :--- | :--- |
| MW | 390.48 Da |
| ALogP | 5.79 |
| TPSA | 55.76 A^2 |
| HBD / HBA / RotB | 1 / 4 / 3 |
| Ro5 Violations | 1 (ALogP>5) |
| QED | 0.6739 |
| PAINS Alerts | None (0) |
| BRENK Alerts | isolated_alkene |

### 2. ChEMBL & PubChem Bioactivity Evidence
- **PubChem:** `CID:10340350` (`assays total = 10`, `active = 0`).
- **NON-PROTEIN TARGET** (None, `CHEMBL3879801`): `Inhibition = 48.3 %` | `CHEMBL1131718` (PMID:10360751) — Ability to inhibit the resorption pits formation by osteoclast-like cell(OCL) induced by 1-alpha,25-dihydroxy vitamin D3 at conc. 0.37 ug/ml.
- **NON-PROTEIN TARGET** (None, `CHEMBL3879801`): `Inhibition = 54.1 %` | `CHEMBL1131718` (PMID:10360751) — Ability to inhibit the resorption pits formation by osteoclast-like cell(OCL) induced by 1-alpha,25-dihydroxy vitamin D3 at conc. 1.11 ug/ml.
- **NON-PROTEIN TARGET** (None, `CHEMBL3879801`): `Inhibition = 62.2 %` | `CHEMBL1131718` (PMID:10360751) — Ability to inhibit the resorption pits formation by osteoclast-like cell(OCL) induced by 1-alpha,25-dihydroxy vitamin D3 at conc. 3.33 ug/ml.
- **NON-PROTEIN TARGET** (None, `CHEMBL3879801`): `Inhibition = 78.1 %` | `CHEMBL1131718` (PMID:10360751) — Ability to inhibit the resorption pits formation by osteoclast-like cell(OCL) induced by 1-alpha,25-dihydroxy vitamin D3 at conc. 10.00 ug/ml.
- **NON-PROTEIN TARGET** (None, `CHEMBL3879801`): `IC50 = 0.7 ug.mL-1` | `CHEMBL1131718` (PMID:10360751) — Ability to inhibit the resorption pits formation by osteoclast-like cell(OCL) induced by 1-alpha,25-dihydroxy vitamin D3.
- **NON-PROTEIN TARGET** (None, `CHEMBL3879801`): `CC50 = 16.8 ug.mL-1` | `CHEMBL1131718` (PMID:10360751) — Cytotoxicity of compound was measured on osteoclastic cells.
- **Unchecked** (None, `CHEMBL612545`): `No. of pits = 74.0` | `CHEMBL1131718` (PMID:10360751) — Bone resorption pits formation by osteoclast-like cell(OCL) induced by 1-alpha,25-dihydroxy vitamin D3 at 0.37 ug/ml concentration
- **Unchecked** (None, `CHEMBL612545`): `No. of pits = 68.0` | `CHEMBL1131718` (PMID:10360751) — Bone resorption pits formation by osteoclast-like cell(OCL) induced by 1-alpha,25-dihydroxy vitamin D3 at 1.11 ug/ml concentration
- **Unchecked** (None, `CHEMBL612545`): `No. of pits = 54.0` | `CHEMBL1131718` (PMID:10360751) — Bone resorption pits formation by osteoclast-like cell(OCL) induced by 1-alpha,25-dihydroxy vitamin D3 at 3.33 ug/ml concentration
- **Unchecked** (None, `CHEMBL612545`): `No. of pits = 32.0` | `CHEMBL1131718` (PMID:10360751) — Bone resorption pits formation by osteoclast-like cell(OCL) induced by 1-alpha,25-dihydroxy vitamin D3 at 10 ug/ml concentration

### 3. Literature & Clinical Cross-Check (EuropePMC / CT.gov / OpenFDA)
- **EuropePMC direct ID search (`"CHEMBL34331"`):** `0` hits.
- `PMID:10360751` (1999): Syntheses of (+/-)-shinflavanone and its structural analogues as potent inhibitors of bone resorption pits formation.

### 4. Verdict Rationale
Preclinical prenylflavanone ((+/-)-shinflavanone, CID:10340350) showing direct cellular cytotoxicity on osteoclastic cells (CC50 = 16.8 ug.mL-1) alongside osteoclast resorption-pit inhibition (IC50 = 0.7 ug.mL-1; 48.3%-78.1% inhibition at 0.37-10.00 ug/mL; CHEMBL3879801, CHEMBL1131718 / PMID:10360751). Also carries RDKit BRENK alert (`isolated_alkene`) and 1 Ro5 violation (ALogP = 5.79), with 0 human PK/trials.