<!-- task_key=pk_cmax_audit:maob_CHEMBL94288 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL94288 (`maob_CHEMBL94288`)

**Target:** `maob` | **Phase:** Catalog | **Verdict:** `PK_SAFETY_BLOCK`

### 1. Human Clinical PK & Database Coverage
- **Human PK (Cmax, fu, %F, t1/2):** 0 measured human PK values (`max_phase = None`, `oral = False`).
- **ClinicalTrials.gov v2 / OpenFDA:** 0 studies; 0 FDA labels.
- **PubChem PUG-REST:** CID `1343074` (`117145-51-4`; inactive in AID 422 14-3-3 HTS; 20 rat lipid assay rows from `PMID:2909740`).

### 2. RDKit & ChEMBL Physicochemical / Alert Profile
| Property | Value |
|---|---|
| MW | 358.24 g/mol |
| ALogP (MolLogP) | 4.92 |
| TPSA | 43.1 A^2 |
| HBD / HBA / RotB | 0 / 3 / 1 |
| Ro5 Violations | 0 |
| QED | 0.6205 |
| RDKit PAINS / Brenk | 0 (None) / 0 (None) |
| InChIKey | `OXVMRDCISUUIHU-UHFFFAOYSA-N` |

- **ChEMBL Structural Alerts:** 0 alerts (though it carries a reactive 4H-3,1-benzoxazin-4-one core).

### 3. ChEMBL Bioactivities (`doc=CHEMBL1124334`, `PMID:2909740`)
- `Rattus norvegicus` plasma lipid effects at 50-200 mg/kg (3 days) or 0.2% diet (3-7 days): total cholesterol `-12.0 %` (50 mg/kg), `-25.0 %` (100/200 mg/kg), `-47.0 %` (0.2% diet 3d), `-39.0 %` (0.2% diet 7d); HDL cholesterol `+40.0 %` (50 mg/kg), `+71.0 %` (100 mg/kg), `+74.0 %` (200 mg/kg).
- `PMID:2909740` explicitly reports that "a metabolite or degradation product is responsible" for lipoprotein changes and notes "no improvement in the narrow therapeutic margin" of `CHEMBL94288`.

### 4. Verdict Rationale
Documented narrow therapeutic margin and active metabolite/degradation-product liability on a 4H-3,1-benzoxazin-4-one ring (`PMID:2909740`), high lipophilicity (`ALogP = 4.92`), and 0 human PK trigger `PK_SAFETY_BLOCK`.