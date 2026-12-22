<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL4300188 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Verdict & Executive Summary: `PK_LOW_EXPOSURE`
- **Candidate**: `15pgdh_CHEMBL4300188` (`CHEMBL4300188`, PubChem `CID:145946483`, InChIKey `NKVOIYNJMQRDHK-NTUHNPAUSA-N`)
- **Target**: `15pgdh` | **ChEMBL Phase**: `max_phase=None` | **ClinicalTrials.gov**: 0 studies | **OpenFDA**: label=0, event=0
- **Human PK Parameters**: `0` human PK studies, `0` reported Cmax, `0` unbound fraction (`fu`), `0` oral bioavailability (`%F`).

### 2. RDKit Physicochemical & Structural Alert Profile
| Property | Value |
| :--- | :--- |
| Formula / MW | `C20H19F4NO2` / `381.37 Da` |
| ALogP / TPSA | `5.109` / `21.7 A^2` |
| HBD / HBA / RotB | `0` / `3` / `5` |
| Lipinski Ro5 Violations / QED | `1` / `0.6722` |
| RDKit PAINS / Brenk | `None` / `None` |
| RDKit Dundee / ChEMBL Alerts | `None` / `None` |

### 3. Live API Evidence (ChEMBL, PubChem, EuropePMC)
_Zero ChEMBL bioactivity records returned for this compound._

**Documents & Literature**:
- Zero ChEMBL documents associated with this molecule.
- **PubChem**: `CID:145946483`, assay_summary_count=`None`, active_assays=`0`
- **EuropePMC**: EuropePMC `inchikey:NKVOIYNJMQRDHK-NTUHNPAUSA-N`: 0 hit(s)

### 4. PK Reachability & Safety Assessment
- **Physicochemical & Exposure Limitation**: Lipophilic tertiary allylamine (`MW = 381.37`, `ALogP = 5.109`, 1 Ro5 violation; `TPSA = 21.70 A^2`, `HBD = 0`, `HBA = 3`, `RotB = 5`, `QED = 0.6722`), predicting poor aqueous solubility, high nonspecific binding/CNS partitioning, and extensive hepatic metabolism. In addition, its 1,3-benzodioxole (methylenedioxyphenyl) ring warrants future CYP3A4 mechanism-based inhibition (MBI) profiling if advanced.
- **Structural Alerts & Bioactivity**: Zero RDKit PAINS/Brenk/Dundee/BMS/Glaxo alerts and zero ChEMBL structural alerts. Zero ChEMBL bioactivity rows, zero ChEMBL compound_records/documents, and zero PubChem bioassays (`CID:145946483`), EuropePMC, ClinicalTrials.gov, or OpenFDA records.
- **PK & Target Gap**: Zero 15-PGDH, hERG, CYP, `%F`, `fu`, or human Cmax/PK data.