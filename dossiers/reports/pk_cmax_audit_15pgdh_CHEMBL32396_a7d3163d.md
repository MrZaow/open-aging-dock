<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL32396 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Verdict & Executive Summary: `PK_LOW_EXPOSURE`
- **Candidate**: `15pgdh_CHEMBL32396` (`CHEMBL32396`, PubChem `CID:13079674`, InChIKey `DHVPPWMQMNKCJK-UHFFFAOYSA-N`)
- **Target**: `15pgdh` | **ChEMBL Phase**: `max_phase=None` | **ClinicalTrials.gov**: 0 studies | **OpenFDA**: label=0, event=0
- **Human PK Parameters**: `0` human PK studies, `0` reported Cmax, `0` unbound fraction (`fu`), `0` oral bioavailability (`%F`).

### 2. RDKit Physicochemical & Structural Alert Profile
| Property | Value |
| :--- | :--- |
| Formula / MW | `C22H21NO3` / `347.41 Da` |
| ALogP / TPSA | `4.618` / `58.56 A^2` |
| HBD / HBA / RotB | `2` / `3` / `8` |
| Lipinski Ro5 Violations / QED | `0` / `0.6242` |
| RDKit PAINS / Brenk | `None` / `None` |
| RDKit Dundee / ChEMBL Alerts | `None` / `None` |

### 3. Live API Evidence (ChEMBL, PubChem, EuropePMC)
| Target ChEMBL ID | Target | Type | Value | Document |
| :--- | :--- | :--- | :--- | :--- |
| `CHEMBL376` | Rattus norvegicus | Diet | = 98.0 % | `CHEMBL1122501` |
| `CHEMBL376` | Rattus norvegicus | Diet | = 103.0 % | `CHEMBL1122501` |
| `CHEMBL376` | Rattus norvegicus | Diet | = 100.0 % | `CHEMBL1122501` |
| `CHEMBL376` | Rattus norvegicus | Diet | = 84.0 % | `CHEMBL1122501` |
| `CHEMBL376` | Rattus norvegicus | Diet | = 81.0 % | `CHEMBL1122501` |
| `CHEMBL376` | Rattus norvegicus | Diet | = 70.0 % | `CHEMBL1122501` |
| `CHEMBL285` | Sterol O-acyltransferase 1 | Inhibition | = 18.0 % | `CHEMBL1122501` |

**Documents & Literature**:
- `CHEMBL1122501` (`PMID:6604816`, 1983): Potential antiatherosclerotic agents. 2. (Aralkylamino)- and (alkylamino) benzoic acid analogues of cetaben.
- **PubChem**: `CID:13079674`, assay_summary_count=`7`, active_assays=`0`
- **EuropePMC**: EuropePMC `query:CHEMBL32396`: 0 hit(s); EuropePMC `inchikey:DHVPPWMQMNKCJK-UHFFFAOYSA-N`: 0 hit(s)

### 4. PK Reachability & Safety Assessment
- **Physicochemical & Exposure Profile**: `MW = 347.41`, `ALogP = 4.618`, `TPSA = 58.56 A^2`, `RotB = 8` (high conformational flexibility), 0 Ro5 violations, `QED = 0.6242`. Carboxylic acid + lipophilic benzyloxy-phenethyl tail favors high albumin binding (low `fu`).
- **Structural Alerts & Bioactivity**: Zero RDKit PAINS/Brenk/Dundee/BMS/Glaxo alerts and zero ChEMBL structural alerts. ChEMBL (`CHEMBL1122501`, `PMID:6604816`) lists 7 records: weak in vitro ACAT (`CHEMBL285`) inhibition (`18.0%`) and rat (`CHEMBL376`) diet sterol/triglyceride assays (`70–103%` of control at `0.025–0.10%` diet).
- **PK & Target Gap**: Zero 15-PGDH, hERG, CYP, `%F`, `fu`, or human Cmax/PK data.