<!-- task_key=pk_cmax_audit:maob_CHEMBL96128 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL96128 (`maob_CHEMBL96128`)

**Target:** `maob` | **Phase:** Catalog | **Verdict:** `PK_SAFETY_BLOCK`

### 1. Human Clinical PK & Database Coverage
- **Human PK (Cmax, fu, %F, t1/2):** 0 clinical human PK values (`max_phase = None`, `oral = False`).
- **ClinicalTrials.gov v2 / OpenFDA:** 0 studies; 0 FDA labels.
- **PubChem PUG-REST:** CID `10361328` (`217073-77-3`, 6 bioassays matching `CHEMBL1130610`).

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
| InChIKey | `OVMZSZKEUOQPIP-UHFFFAOYSA-N` |

- **ChEMBL Structural Alerts:** 0 alerts.

### 3. ChEMBL Bioactivities & Preclinical PK (`doc=CHEMBL1130610`, `PMID:9873623`)
- `Homo sapiens` HMLR immunosuppressant activity: `IC50 = 850.0 nM` (pChEMBL 6.07).
- `Rattus norvegicus` MLR immunosuppressant activity: `IC50 = 270.0 nM` (pChEMBL 6.57).
- Aqueous solubility (pH 7.3): `0.4 ug.mL-1`.
- Preclinical PK (species unspecified in ChEMBL ADMET assays): `T1/2 = 13.7 hr`, `Cmax = 1266.14 nM`, `AUC = 7000.0 ng.hr.mL-1`.

### 4. Verdict Rationale
Although preclinical `Cmax = 1266.14 nM` is measurable, it exceeds both the rat MLR (`270.0 nM`) and human HMLR (`850.0 nM`) immunosuppressive IC50 values, creating a direct systemic immunosuppression liability alongside poor aqueous solubility (`0.4 ug.mL-1`) and zero human clinical PK (`PK_SAFETY_BLOCK`).