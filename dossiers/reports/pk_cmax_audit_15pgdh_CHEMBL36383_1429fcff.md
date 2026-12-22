<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL36383 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Verdict & Executive Summary: `PK_SAFETY_BLOCK`
- **Candidate**: `15pgdh_CHEMBL36383` (`CHEMBL36383`, PubChem `CID:14913675`, InChIKey `NCAKHTZAZFEUOI-UHFFFAOYSA-N`)
- **Target**: `15pgdh` | **ChEMBL Phase**: `max_phase=None` | **ClinicalTrials.gov**: 0 studies | **OpenFDA**: label=0, event=0
- **Human PK Parameters**: `0` human PK studies, `0` reported Cmax, `0` unbound fraction (`fu`), `0` oral bioavailability (`%F`).

### 2. RDKit Physicochemical & Structural Alert Profile
| Property | Value |
| :--- | :--- |
| Formula / MW | `C23H24N2O5` / `408.45 Da` |
| ALogP / TPSA | `4.545` / `94.57 A^2` |
| HBD / HBA / RotB | `1` / `6` / `5` |
| Lipinski Ro5 Violations / QED | `0` / `0.6657` |
| RDKit PAINS / Brenk | `None` / `None` |
| RDKit Dundee / ChEMBL Alerts | `None` / `None` |

### 3. Live API Evidence (ChEMBL, PubChem, EuropePMC)
| Target ChEMBL ID | Target | Type | Value | Document |
| :--- | :--- | :--- | :--- | :--- |
| `CHEMBL375` | Mus musculus | Glucose normalisation | = 91.0 % | `CHEMBL1125685` |
| `CHEMBL375` | Mus musculus | Glucose normalisation | = 64.0 % | `CHEMBL1125685` |

**Documents & Literature**:
- `CHEMBL1125685` (`PMID:2033578`, 1991): Benzyloxazolidine-2,4-diones as potent hypoglycemic agents.
- **PubChem**: `CID:14913675`, assay_summary_count=`2`, active_assays=`0`
- **EuropePMC**: EuropePMC `query:CHEMBL36383`: 0 hit(s); EuropePMC `inchikey:NCAKHTZAZFEUOI-UHFFFAOYSA-N`: 0 hit(s)

### 4. PK Reachability & Safety Assessment
- **Potent In Vivo Off-Target Metabolic Hazard**: In ChEMBL (`CHEMBL1125685`, `PMID:2033578`), this benzyloxazolidine-2,4-dione achieved `91.0%` blood glucose normalization at `0.2 mg/kg` and `64.0%` at `0.1 mg/kg` in ob/ob mice (`CHEMBL375`) relative to `50 mg/kg` ciglitazone (~250-500x higher in vivo potency). A sub-mg/kg PPAR-gamma/glitazone-class insulin-sensitizing/hypoglycemic pharmacophore presents severe off-target metabolic, fluid-retention, and cardiovascular safety risks.
- **Structural Alerts**: Zero RDKit PAINS/Brenk/Dundee/BMS/Glaxo or ChEMBL alerts (`MW = 408.45`, `ALogP = 4.545`, `TPSA = 94.57 A^2`, `QED = 0.6657`).
- **PK & Target Gap**: Zero 15-PGDH, PPAR-gamma binding, hERG, human Cmax, `fu`, or `%F` data.