<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3318511 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Verdict & Executive Summary: `PK_LOW_EXPOSURE`
- **Candidate**: `15pgdh_CHEMBL3318511` (`CHEMBL3318511`, PubChem `CID:118708960`, InChIKey `IYHVUQVMGVBAHF-UHFFFAOYSA-N`)
- **Target**: `15pgdh` | **ChEMBL Phase**: `max_phase=None` | **ClinicalTrials.gov**: 0 studies | **OpenFDA**: label=0, event=0
- **Human PK Parameters**: `0` human PK studies, `0` reported Cmax, `0` unbound fraction (`fu`), `0` oral bioavailability (`%F`).

### 2. RDKit Physicochemical & Structural Alert Profile
| Property | Value |
| :--- | :--- |
| Formula / MW | `C20H17F3O2S` / `378.41 Da` |
| ALogP / TPSA | `5.855` / `37.3 A^2` |
| HBD / HBA / RotB | `1` / `3` / `4` |
| Lipinski Ro5 Violations / QED | `1` / `0.7245` |
| RDKit PAINS / Brenk | `None` / `None` |
| RDKit Dundee / ChEMBL Alerts | `None` / `MLSMR:Ketone` |

### 3. Live API Evidence (ChEMBL, PubChem, EuropePMC)
| Target ChEMBL ID | Target | Type | Value | Document |
| :--- | :--- | :--- | :--- | :--- |
| `CHEMBL4835` | L-lactate dehydrogenase A chain | IC50 | > 100000.0 nM | `CHEMBL3352775` |

**Documents & Literature**:
- `CHEMBL3352775` (`PMID:25037916`, 2014): Identification of substituted 3-hydroxy-2-mercaptocyclohex-2-enones as potent inhibitors of human lactate dehydrogenase.
- **PubChem**: `CID:118708960`, assay_summary_count=`1`, active_assays=`0`
- **EuropePMC**: EuropePMC `query:CHEMBL3318511`: 0 hit(s); EuropePMC `inchikey:IYHVUQVMGVBAHF-UHFFFAOYSA-N`: 0 hit(s)

### 4. PK Reachability & Safety Assessment
- **Physicochemical & Exposure Limitation**: High lipophilicity (`ALogP = 5.855`, 1 Ro5 violation; `MW = 378.41`, `TPSA = 37.30 A^2`, `QED = 0.7245`) coupled with an acidic 3-hydroxycyclohex-2-en-1-one enol core (expected ionization at physiological pH 7.4), limiting passive permeability/free target exposure.
- **Structural Alerts & Bioactivity**: Zero RDKit PAINS/Brenk/Dundee/BMS/Glaxo alerts (`MLSMR: Ketone` only in ChEMBL). Single ChEMBL record (`CHEMBL3352775`, `PMID:25037916`) shows human LDHA (`CHEMBL4835`) `IC50 > 100000.0 nM` (inactive). While `PMID:25037916` notes `F=45%` in rats for an optimized series analog, `CHEMBL3318511` itself has zero PK measurements.
- **PK & Target Gap**: Zero 15-PGDH, hERG, CYP, `%F`, `fu`, or human Cmax/PK data.