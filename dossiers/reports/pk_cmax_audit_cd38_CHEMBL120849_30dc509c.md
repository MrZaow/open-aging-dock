<!-- task_key=pk_cmax_audit:cd38_CHEMBL120849 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Verdict & Executive Summary: `PK_SAFETY_BLOCK`
- **Candidate**: `cd38_CHEMBL120849` (`CHEMBL120849`, PubChem `CID:21037620`, InChIKey `ZMABZYFTPAMERF-UHFFFAOYSA-N`)
- **Target**: `cd38` | **ChEMBL Phase**: `max_phase=None` | **ClinicalTrials.gov**: 0 studies | **OpenFDA**: label=0, event=0
- **Human PK Parameters**: `0` human PK studies, `0` reported Cmax, `0` unbound fraction (`fu`), `0` oral bioavailability (`%F`).

### 2. RDKit Physicochemical & Structural Alert Profile
| Property | Value |
| :--- | :--- |
| Formula / MW | `C20H19ClN4O` / `366.85 Da` |
| ALogP / TPSA | `4.242` / `48.47 A^2` |
| HBD / HBA / RotB | `1` / `3` / `2` |
| Lipinski Ro5 Violations / QED | `0` / `0.7375` |
| RDKit PAINS / Brenk | `None` / `None` |
| RDKit Dundee / ChEMBL Alerts | `None` / `None` |

### 3. Live API Evidence (ChEMBL, PubChem, EuropePMC)
| Target ChEMBL ID | Target | Type | Value | Document |
| :--- | :--- | :--- | :--- | :--- |
| `CHEMBL5102` | Transient receptor potential cation channel subfamily V member 1 | IC50 | = 278.0 nM | `CHEMBL1136303` |
| `CHEMBL5102` | Transient receptor potential cation channel subfamily V member 1 | IC50 | = 479.0 nM | `CHEMBL1136303` |

**Documents & Literature**:
- `CHEMBL1136303` (`PMID:14505681`, 2003): 4-(2-pyridyl)piperazine-1-carboxamides: potent vanilloid receptor 1 antagonists.
- **PubChem**: `CID:21037620`, assay_summary_count=`2`, active_assays=`2`
- **EuropePMC**: EuropePMC `query:CHEMBL120849`: 0 hit(s); EuropePMC `inchikey:ZMABZYFTPAMERF-UHFFFAOYSA-N`: 0 hit(s)

### 4. PK Reachability & Safety Assessment
- **Off-Target Safety Block**: Confirmed sub-micromolar antagonist of TRPV1 (`CHEMBL5102`) in HEK293 FLIPR assays (`CHEMBL1136303`, `PMID:14505681`): `IC50 = 278.0 nM` (low pH activation) and `IC50 = 479.0 nM` (capsaicin activation). Systemic TRPV1 antagonism is a well-characterized clinical safety liability (hyperthermia and impaired noxious heat sensation), blocking chronic geroprotective use without target separation.
- **Structural Alerts**: Zero RDKit PAINS/Brenk/Dundee/BMS/Glaxo alerts and zero ChEMBL structural alerts (`MW = 366.85`, `ALogP = 4.242`, `QED = 0.7375`). Note `PMID:14505681` reports rat `F%=15.1` for series compound 18, not `CHEMBL120849`.
- **PK & Target Gap**: Zero CD38, hERG, human Cmax, `fu`, or `%F` data.