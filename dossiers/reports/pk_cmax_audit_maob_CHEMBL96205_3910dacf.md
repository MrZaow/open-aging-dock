<!-- task_key=pk_cmax_audit:maob_CHEMBL96205 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL96205 (`maob_CHEMBL96205`)

**Target:** `maob` | **Phase:** Catalog | **Verdict:** `PK_SAFETY_BLOCK`

### 1. Human Clinical PK & Database Coverage
- **Human PK (Cmax, fu, %F, t1/2):** 0 measured human PK values (`max_phase = None`, `oral = False`).
- **ClinicalTrials.gov v2 / OpenFDA:** 0 studies; 0 FDA labels.
- **PubChem PUG-REST:** CID `44327058` (2 bioassays matching `CHEMBL1130610`).

### 2. RDKit & ChEMBL Physicochemical / Alert Profile
| Property | Value |
|---|---|
| MW | 375.35 g/mol |
| ALogP (MolLogP) | 4.46 |
| TPSA | 56.15 A^2 |
| HBD / HBA / RotB | 1 / 3 / 4 |
| Ro5 Violations | 0 |
| QED | 0.7325 |
| RDKit PAINS / Brenk | 0 (None) / 0 (None) |
| InChIKey | `PCPYJEUSRNAXGL-UHFFFAOYSA-N` |

- **ChEMBL Structural Alerts:** 0 alerts.

### 3. ChEMBL Bioactivities (`doc=CHEMBL1130610`, `PMID:9873623`)
- `Homo sapiens` HMLR immunosuppressant activity: `IC50 = 340.0 nM` (pChEMBL 6.47).
- `Rattus norvegicus` MLR immunosuppressant activity: `IC50 = 1000.0 nM` (pChEMBL 6.00).
- 0 MAO-B, hERG, or compound-specific Cmax/t1/2 records.

### 4. Verdict Rationale
Sub-micromolar human leukocyte immunosuppressive activity (`HMLR IC50 = 340.0 nM`) represents a potent human immune off-target risk (`PK_SAFETY_BLOCK`), compounded by `ALogP = 4.46` and zero human PK data.