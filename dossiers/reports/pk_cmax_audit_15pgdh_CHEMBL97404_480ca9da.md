<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL97404 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Verdict & Executive Summary: `PK_SAFETY_BLOCK`
- **Candidate**: `15pgdh_CHEMBL97404` (`CHEMBL97404`, PubChem `CID:44327470`, InChIKey `GKJLIOTYBSGCRC-UHFFFAOYSA-N`)
- **Target**: `15pgdh` | **ChEMBL Phase**: `max_phase=None` | **ClinicalTrials.gov**: 0 studies | **OpenFDA**: label=0, event=0
- **Human PK Parameters**: `0` human PK studies, `0` reported Cmax, `0` unbound fraction (`fu`), `0` oral bioavailability (`%F`).

### 2. RDKit Physicochemical & Structural Alert Profile
| Property | Value |
| :--- | :--- |
| Formula / MW | `C19H22N2` / `278.4 Da` |
| ALogP / TPSA | `3.321` / `19.03 A^2` |
| HBD / HBA / RotB | `1` / `1` / `3` |
| Lipinski Ro5 Violations / QED | `0` / `0.8534` |
| RDKit PAINS / Brenk | `None` / `triple_bond` |
| RDKit Dundee / ChEMBL Alerts | `triple bond` / `Dundee:triple bond` |

### 3. Live API Evidence (ChEMBL, PubChem, EuropePMC)
| Target ChEMBL ID | Target | Type | Value | Document |
| :--- | :--- | :--- | :--- | :--- |
| `CHEMBL342` | Glutamate receptor ionotropic, NMDA 3A | IC50 | = 53000.0 nM | `CHEMBL1131994` |
| `CHEMBL2096666` | Glutamate NMDA receptor; Grin1/Grin2b | IC50 | = 1100.0 nM | `CHEMBL1131994` |
| `CHEMBL401` | Glutamate receptor ionotropic, NMDA 2C | IC50 | = 56000.0 nM | `CHEMBL1131994` |

**Documents & Literature**:
- `CHEMBL1131994` (`PMID:10522697`, 1999): Discovery of subtype-selective NMDA receptor ligands: 4-benzyl-1-piperidinylalkynylpyrroles, pyrazoles and imidazoles as NR1A/2B antagonists.
- **PubChem**: `CID:44327470`, assay_summary_count=`4`, active_assays=`2`
- **EuropePMC**: EuropePMC `query:CHEMBL97404`: 0 hit(s); EuropePMC `inchikey:GKJLIOTYBSGCRC-UHFFFAOYSA-N`: 0 hit(s)

### 4. PK Reachability & Safety Assessment
- **Safety / Structural Alert & CNS Off-Target Block**: Flagged by RDKit Brenk (`triple_bond`) and RDKit/ChEMBL Dundee (`triple bond`) for its terminal alkyne (`C#Cc1cc[nH]c1`) reactive/CYP-inactivation risk. Additionally, low polarity (`TPSA = 19.03 A^2`, `MW = 278.40`, `ALogP = 3.321`) favors high BBB penetration alongside confirmed NMDA receptor Grin1/Grin2b (`CHEMBL2096666`) antagonism (`IC50 = 1100.0 nM`, `CHEMBL1131994`, `PMID:10522697`), with weaker activity on NR1A/2A (`CHEMBL342`, `IC50 = 53000.0 nM`) and NR1A/2C (`CHEMBL401`, `IC50 = 56000.0 nM`).
- **Target & PK Gap**: Zero 15-PGDH biochemical/cellular assay data, zero hERG/CYP/fu/%F data, and zero human PK/Cmax.