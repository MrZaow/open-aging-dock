<!-- task_key=pk_cmax_audit:cd38_CHEMBL41645 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Verdict & Executive Summary: `PK_LOW_EXPOSURE`
- **Candidate**: `cd38_CHEMBL41645` (`CHEMBL41645`, PubChem `CID:478723`, InChIKey `FUONBRHXSQRZEN-UHFFFAOYSA-N`)
- **Target**: `cd38` | **ChEMBL Phase**: `max_phase=None` | **ClinicalTrials.gov**: 0 studies | **OpenFDA**: label=0, event=0
- **Human PK Parameters**: `0` human PK studies, `0` reported Cmax, `0` unbound fraction (`fu`), `0` oral bioavailability (`%F`).

### 2. RDKit Physicochemical & Structural Alert Profile
| Property | Value |
| :--- | :--- |
| Formula / MW | `C22H15FN2O2` / `358.37 Da` |
| ALogP / TPSA | `3.896` / `65.09 A^2` |
| HBD / HBA / RotB | `1` / `2` / `3` |
| Lipinski Ro5 Violations / QED | `0` / `0.6037` |
| RDKit PAINS / Brenk | `None` / `None` |
| RDKit Dundee / ChEMBL Alerts | `None` / `None` |

### 3. Live API Evidence (ChEMBL, PubChem, EuropePMC)
| Target ChEMBL ID | Target | Type | Value | Document |
| :--- | :--- | :--- | :--- | :--- |
| `CHEMBL370` | Human alphaherpesvirus 2 | MIC | = 0.82 ug.mL-1 | `CHEMBL1127020` |
| `CHEMBL370` | Human alphaherpesvirus 2 | MTL | = 12.5 ug ml-1 | `CHEMBL1127020` |
| `CHEMBL370` | Human alphaherpesvirus 2 | MED | Not quantified (Inactive/None) | `CHEMBL1127020` |
| `CHEMBL370` | Human alphaherpesvirus 2 | MTD | > 200.0 mg kg-1 | `CHEMBL1127020` |

**Documents & Literature**:
- `CHEMBL1127020` (`PMID:8388470`, 1993): 3-Quinolinecarboxamides. A series of novel orally-active antiherpetic agents.
- **PubChem**: `CID:478723`, assay_summary_count=`6`, active_assays=`0`
- **EuropePMC**: EuropePMC `query:CHEMBL41645`: 0 hit(s); EuropePMC `inchikey:FUONBRHXSQRZEN-UHFFFAOYSA-N`: 0 hit(s)

### 4. PK Reachability & Safety Assessment
- **Physicochemical & Preclinical Exposure Profile**: `MW = 358.37`, `ALogP = 3.896`, `TPSA = 65.09 A^2`, 0 Ro5 violations, `QED = 0.6037`, zero RDKit PAINS/Brenk/Dundee/BMS/Glaxo or ChEMBL structural alerts. In `CHEMBL1127020` (`PMID:8388470`), showed anti-HSV-2 (`CHEMBL370`) `MIC = 0.82 ug/mL`, Vero cell maximum tolerated level `MTL = 12.5 ug/mL` (~34.9 uM, ~15x above MIC), and female mouse oral `MTD > 200.0 mg/kg` (no quantitative mouse or human Cmax/AUC reported for `CHEMBL41645`; `PMID:8388470` notes sustained plasma levels only for analog 97).
- **PK & Target Gap**: Zero CD38, hERG, CYP, human Cmax, `fu`, or `%F` data.