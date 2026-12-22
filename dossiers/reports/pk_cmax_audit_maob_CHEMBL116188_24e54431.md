<!-- task_key=pk_cmax_audit:maob_CHEMBL116188 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL116188 (`maob_CHEMBL116188`)

**Target:** `maob` | **Phase:** Catalog | **Verdict:** `PK_LOW_EXPOSURE`

### 1. Human Clinical PK & Database Coverage
- **Human PK (Cmax, fu, %F, t1/2):** 0 measured human PK values (`max_phase = None`, `oral = False`).
- **ClinicalTrials.gov v2 / OpenFDA:** 0 studies; 0 FDA drug labels.
- **PubChem PUG-REST:** CID `10021219` (7 bioassays corresponding to the same mouse *P. berghei* study).

### 2. RDKit & ChEMBL Physicochemical / Alert Profile
| Property | Value |
|---|---|
| MW | 357.33 g/mol |
| ALogP (MolLogP) | 4.87 |
| TPSA | 50.19 A^2 |
| HBD / HBA / RotB | 1 / 3 / 1 |
| Ro5 Violations | 0 |
| QED | 0.6758 |
| RDKit PAINS / Brenk | 0 (None) / 0 (None) |
| InChIKey | `CAGOCZMIRJLYIE-UHFFFAOYSA-N` |

- **ChEMBL Structural Alerts:** 1 alert (`MLSMR:Ketone`).

### 3. ChEMBL Bioactivities (`doc=CHEMBL1126276`, `PMID:1404226`)
- `Plasmodium berghei` infected mouse survival/cure after subcutaneous dosing: 5.0 cured mice at 640 and 320 mg/kg SC; 4.0 cured mice at 160 mg/kg SC; delta mean survival time 10.8 (160 mg/kg), 8.2 (80 mg/kg), 4.6 (40 mg/kg), and 2.7 (20 mg/kg) SC.
- 0 MAO-B, hERG, cytotoxicity, or plasma PK/Cmax records.

### 4. Verdict Rationale
Although `CHEMBL116188` satisfies Ro5 (ALogP 4.87, QED 0.6758, 0 PAINS/Brenk) and showed mouse SC tolerability up to 640 mg/kg, high lipophilicity (ALogP 4.87), reliance on high subcutaneous doses in mice, and zero human PK/Cmax/%F/fu data dictate `PK_LOW_EXPOSURE`.