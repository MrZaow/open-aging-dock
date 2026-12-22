<!-- task_key=pk_cmax_audit:cd38_CHEMBL3318280 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Verdict & Executive Summary: `PK_LOW_EXPOSURE`
- **Candidate**: `cd38_CHEMBL3318280` (`CHEMBL3318280`, PubChem `CID:698242`, InChIKey `QEFWZLKEXGGIAC-UHFFFAOYSA-N`)
- **Target**: `cd38` | **ChEMBL Phase**: `max_phase=None` | **ClinicalTrials.gov**: 0 studies | **OpenFDA**: label=0, event=0
- **Human PK Parameters**: `0` human PK studies, `0` reported Cmax, `0` unbound fraction (`fu`), `0` oral bioavailability (`%F`).

### 2. RDKit Physicochemical & Structural Alert Profile
| Property | Value |
| :--- | :--- |
| Formula / MW | `C18H15NO4S` / `341.39 Da` |
| ALogP / TPSA | `3.412` / `64.63 A^2` |
| HBD / HBA / RotB | `1` / `4` / `3` |
| Lipinski Ro5 Violations / QED | `0` / `0.7928` |
| RDKit PAINS / Brenk | `None` / `None` |
| RDKit Dundee / ChEMBL Alerts | `None` / `MLSMR:Hetero_hetero` |

### 3. Live API Evidence (ChEMBL, PubChem, EuropePMC)
| Target ChEMBL ID | Target | Type | Value | Document |
| :--- | :--- | :--- | :--- | :--- |
| `CHEMBL612545` | Unchecked | Activity | = 36.6 % | `CHEMBL3352524` |
| `CHEMBL361` | Saccharomyces cerevisiae | Activity | > 90.0 % | `CHEMBL3352524` |
| `CHEMBL3706568` | HEK-293T | Activity | = 87.5 % | `CHEMBL3352524` |

**Documents & Literature**:
- `CHEMBL3352524` (`PMID:25027940`, 2014): Identification of arylsulfonamides as ExoU inhibitors.
- **PubChem**: `CID:698242`, assay_summary_count=`13`, active_assays=`0`
- **EuropePMC**: EuropePMC `query:CHEMBL3318280`: 0 hit(s); EuropePMC `inchikey:QEFWZLKEXGGIAC-UHFFFAOYSA-N`: 0 hit(s)

### 4. PK Reachability & Safety Assessment
- **Physicochemical & Exposure Profile**: `MW = 341.39`, `ALogP = 3.412`, `TPSA = 64.63 A^2`, `HBD = 1`, `HBA = 4`, `RotB = 3`, 0 Ro5 violations, `QED = 0.7928`. Zero RDKit PAINS/Brenk/Dundee/BMS/Glaxo alerts (`MLSMR: Hetero_hetero` sulfonamide motif only in ChEMBL).
- **Bioactivity**: In `CHEMBL3352524` (`PMID:25027940`), showed `36.6%` inhibition of *P. aeruginosa* ExoU in yeast at `5 uM` with low cytotoxicity (`87.5%` HEK293T viability at `5 uM` after 48 h, `CHEMBL3706568`; `>90.0%` *S. cerevisiae* viability at `5 uM`, `CHEMBL361`). Inactive across 13 PubChem assays (`CID:698242`).
- **PK & Target Gap**: Zero CD38, hERG, CYP, `%F`, `fu`, or human Cmax/PK data.