<!-- task_key=pk_cmax_audit:maob_CHEMBL96233 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL96233 (`maob_CHEMBL96233`)

**Target:** `maob` | **Phase:** Catalog | **Verdict:** `PK_SAFETY_BLOCK`

### 1. Human Clinical PK & Database Coverage
- **Human PK (Cmax, fu, %F, t1/2):** 0 measured human PK values (`max_phase = None`, `oral = False`).
- **ClinicalTrials.gov v2 / OpenFDA:** 0 studies; 0 FDA labels.
- **PubChem PUG-REST:** CID `44327157` (2 bioassays from `PMID:9873623`).

### 2. RDKit & ChEMBL Physicochemical / Alert Profile
| Property | Value |
|---|---|
| MW | 363.31 g/mol |
| ALogP (MolLogP) | 4.59 |
| TPSA | 46.92 A^2 |
| HBD / HBA / RotB | 1 / 2 / 3 |
| Ro5 Violations | 0 |
| QED | 0.6921 |
| RDKit PAINS / Brenk | 0 (None) / 0 (None) |
| InChIKey | `QSWBHUPCVXVMTC-UHFFFAOYSA-N` |

- **ChEMBL Structural Alerts:** 0 alerts.

### 3. ChEMBL Bioactivities (`doc=CHEMBL1130610`, `PMID:9873623`)
- `Rattus norvegicus` mixed leukocyte response (MLR) immunosuppressant activity: `IC50 = 220.0 nM` (pChEMBL 6.66).
- `Homo sapiens` mixed leukocyte response (HMLR) immunosuppressant activity: `IC50 = 3100.0 nM` (pChEMBL 5.51).
- 0 MAO-B, hERG, or compound-specific Cmax/t1/2 records.

### 4. Verdict Rationale
Potent sub-micromolar immunosuppressive off-target activity (`220.0 nM` in rat MLR, `3100.0 nM` in human HMLR) on a pyrazole carboxamide immunosuppressant lead series (`PMID:9873623`), combined with high lipophilicity (`ALogP = 4.59`) and zero human PK, justifies `PK_SAFETY_BLOCK`.