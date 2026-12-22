<!-- task_key=pk_cmax_audit:cd38_CHEMBL60726 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Verdict & Executive Summary: `PK_SAFETY_BLOCK`
- **Candidate**: `cd38_CHEMBL60726` (`CHEMBL60726`, PubChem `CID:14969519`, InChIKey `ZOJINEROEAFDJA-UHFFFAOYSA-N`)
- **Target**: `cd38` | **ChEMBL Phase**: `max_phase=None` | **ClinicalTrials.gov**: 0 studies | **OpenFDA**: label=0, event=0
- **Human PK Parameters**: `0` human PK studies, `0` reported Cmax, `0` unbound fraction (`fu`), `0` oral bioavailability (`%F`).

### 2. RDKit Physicochemical & Structural Alert Profile
| Property | Value |
| :--- | :--- |
| Formula / MW | `C21H21N3O4` / `379.42 Da` |
| ALogP / TPSA | `3.179` / `83.76 A^2` |
| HBD / HBA / RotB | `0` / `4` / `3` |
| Lipinski Ro5 Violations / QED | `0` / `0.6056` |
| RDKit PAINS / Brenk | `None` / `nitro_group, Oxygen-nitrogen_single_bond` |
| RDKit Dundee / ChEMBL Alerts | `nitro group, Oxygen-nitrogen single bond` / `Dundee:nitro group, Dundee:Oxygen-nitrogen single bond, MLSMR:Dye 16 (1)` |

### 3. Live API Evidence (ChEMBL, PubChem, EuropePMC)
| Target ChEMBL ID | Target | Type | Value | Document |
| :--- | :--- | :--- | :--- | :--- |
| `CHEMBL2868` | Vasopressin V1a receptor | IC50 | = 3100.0 nM | `CHEMBL1126733` |
| `CHEMBL3766` | Vasopressin V2 receptor | IC50 | > 100000.0 nM | `CHEMBL1126733` |

**Documents & Literature**:
- `CHEMBL1126733` (`PMID:8393113`, 1993): Orally active, nonpeptide vasopressin V1 antagonists. A novel series of 1-(1-substituted 4-piperidyl)-3,4-dihdyro-2(1H)-quinolinone.
- **PubChem**: `CID:14969519`, assay_summary_count=`2`, active_assays=`1`
- **EuropePMC**: EuropePMC `query:CHEMBL60726`: 0 hit(s); EuropePMC `inchikey:ZOJINEROEAFDJA-UHFFFAOYSA-N`: 0 hit(s)

### 4. PK Reachability & Safety Assessment
- **Safety / Structural Alert Block**: Carries an aromatic nitro moiety flagged by RDKit Brenk (`nitro_group`, `Oxygen-nitrogen_single_bond`), RDKit Dundee (`nitro group`, `Oxygen-nitrogen single bond`), and ChEMBL structural alerts (`MLSMR: Dye 16 (1)`). Aromatic nitro groups carry well-known nitroreductase/genotoxicity reactive-metabolite hazards unsuitable for chronic geroprotective dosing.
- **Off-Target Pharmacology**: In ChEMBL document `CHEMBL1126733` (`PMID:8393113`), `CHEMBL60726` displaced [3H]-AVP at rat liver Vasopressin V1a (`CHEMBL2868`, `IC50 = 3100.0 nM`) and was inactive at V2 (`CHEMBL3766`, `IC50 > 100000.0 nM`).
- **Target & PK Gap**: Zero CD38 enzymatic/cellular inhibition data, zero hERG/CYP/plasma-protein binding (`fu`) or oral bioavailability (`%F`), and zero human Cmax/PK records.