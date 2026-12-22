<!-- task_key=pk_cmax_audit:ephx2_CHEMBL4301136 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL4301136 (`ephx2_CHEMBL4301136`)

**Target:** `ephx2` | **Phase:** Catalog | **Verdict:** `PK_LOW_EXPOSURE`

### 1. Human Clinical PK & Database Coverage
- **Human PK (Cmax, fu, %F, t1/2):** 0 measured human PK values (`max_phase = None`, `oral = False`).
- **ClinicalTrials.gov v2 / OpenFDA:** 0 studies; 0 FDA labels.
- **PubChem PUG-REST:** CID `134816931` (0 bioassays).

### 2. RDKit & ChEMBL Physicochemical / Alert Profile
| Property | Value |
|---|---|
| MW | 444.54 g/mol |
| ALogP (MolLogP) | 3.02 |
| TPSA | 119.94 A^2 |
| HBD / HBA / RotB | 2 / 8 / 6 |
| Ro5 Violations | 0 |
| QED | 0.603 |
| RDKit PAINS / Brenk | 0 (None) / 0 (None) |
| InChIKey | `MHICMHXBACGZKN-UHFFFAOYSA-N` |

- **ChEMBL Structural Alerts:** 0 alerts.

### 3. ChEMBL Bioactivities
- `CHEMBL4301136` direct activities: 0 records.
- Salt `CHEMBL4175341` (`parent_chembl_id = CHEMBL4301136`, `doc=CHEMBL4145451`, `PMID:29274493`): `Mycobacterium tuberculosis` `MIC50 = 19200.0 nM`, `MIC90 > 100000.0 nM`, `Activity = 61.7 %`. `PMID:29274493` reports this 1,3,5-triazaspiro[5.5]undeca-2,4-diene series targets *M. tuberculosis* DHFR with low cytotoxicity in representative analogs.

### 4. Verdict Rationale
Zero PAINS/Brenk/ChEMBL alerts and no potent (<1 uM) human off-target bioactivities were found, but high `TPSA = 119.94 A^2` (8 HBA, diamino-dihydrotriazine) and zero human or preclinical PK/Cmax/fu/%F data warrant `PK_LOW_EXPOSURE`.