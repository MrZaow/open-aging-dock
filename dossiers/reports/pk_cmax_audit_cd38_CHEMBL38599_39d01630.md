<!-- task_key=pk_cmax_audit:cd38_CHEMBL38599 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Verdict & Executive Summary: `PK_LOW_EXPOSURE`
- **Candidate**: `cd38_CHEMBL38599` (`CHEMBL38599`, PubChem `CID:44287575`, InChIKey `HTOJULRHARTVDL-UHFFFAOYSA-N`)
- **Target**: `cd38` | **ChEMBL Phase**: `max_phase=None` | **ClinicalTrials.gov**: 0 studies | **OpenFDA**: label=0, event=0
- **Human PK Parameters**: `0` human PK studies, `0` reported Cmax, `0` unbound fraction (`fu`), `0` oral bioavailability (`%F`).

### 2. RDKit Physicochemical & Structural Alert Profile
| Property | Value |
| :--- | :--- |
| Formula / MW | `C23H18N2O2` / `354.41 Da` |
| ALogP / TPSA | `4.867` / `47.18 A^2` |
| HBD / HBA / RotB | `0` / `3` / `1` |
| Lipinski Ro5 Violations / QED | `0` / `0.6264` |
| RDKit PAINS / Brenk | `None` / `None` |
| RDKit Dundee / ChEMBL Alerts | `None` / `None` |

### 3. Live API Evidence (ChEMBL, PubChem, EuropePMC)
| Target ChEMBL ID | Target | Type | Value | Document |
| :--- | :--- | :--- | :--- | :--- |
| `CHEMBL369` | Cavia porcellus | IC50 | > 2000.0 nM | `CHEMBL1126379` |
| `CHEMBL369` | Cavia porcellus | Intrinsic activity | = 0.21 | `CHEMBL1126379` |

**Documents & Literature**:
- `CHEMBL1126379` (`PMID:None`, 1992): Pyrrole analogues of the pyrrolidinone moiety of the potassium channel activator cromakalim as relaxants of guinea pig trachealis.
- **PubChem**: `CID:44287575`, assay_summary_count=`2`, active_assays=`0`
- **EuropePMC**: EuropePMC `query:CHEMBL38599`: 0 hit(s); EuropePMC `inchikey:HTOJULRHARTVDL-UHFFFAOYSA-N`: 0 hit(s)

### 4. PK Reachability & Safety Assessment
- **Physicochemical & Exposure Profile**: Borderline high lipophilicity (`ALogP = 4.867`, `MW = 354.41`, `TPSA = 47.18 A^2`, `RotB = 1`, 0 Ro5 violations, `QED = 0.6264`), predicting low aqueous solubility and substantial plasma protein binding without formulation data.
- **Structural Alerts & Bioactivity**: Zero RDKit PAINS/Brenk/Dundee/BMS/Glaxo alerts and zero ChEMBL structural alerts. Only 2 ChEMBL records (`CHEMBL1126379`, 1992 J Med Chem cromakalim analog paper, `PMID: None`): weak guinea pig (`CHEMBL369`) trachealis relaxant activity (`IC50 > 2000.0 nM`, intrinsic activity `0.21`).
- **PK & Target Gap**: Zero CD38, hERG, CYP, `%F`, `fu`, or human Cmax/PK data.