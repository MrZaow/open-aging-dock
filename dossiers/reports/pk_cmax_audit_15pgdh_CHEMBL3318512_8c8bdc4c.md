<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3318512 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Verdict & Executive Summary: `PK_LOW_EXPOSURE`
- **Candidate**: `15pgdh_CHEMBL3318512` (`CHEMBL3318512`, PubChem `CID:118708961`, InChIKey `RKBZJPCSUPCIEJ-UHFFFAOYSA-N`)
- **Target**: `15pgdh` | **ChEMBL Phase**: `max_phase=None` | **ClinicalTrials.gov**: 0 studies | **OpenFDA**: label=0, event=0
- **Human PK Parameters**: `0` human PK studies, `0` reported Cmax, `0` unbound fraction (`fu`), `0` oral bioavailability (`%F`).

### 2. RDKit Physicochemical & Structural Alert Profile
| Property | Value |
| :--- | :--- |
| Formula / MW | `C20H20O2S` / `324.45 Da` |
| ALogP / TPSA | `5.145` / `37.3 A^2` |
| HBD / HBA / RotB | `1` / `3` / `4` |
| Lipinski Ro5 Violations / QED | `1` / `0.8454` |
| RDKit PAINS / Brenk | `None` / `None` |
| RDKit Dundee / ChEMBL Alerts | `None` / `MLSMR:Ketone` |

### 3. Live API Evidence (ChEMBL, PubChem, EuropePMC)
| Target ChEMBL ID | Target | Type | Value | Document |
| :--- | :--- | :--- | :--- | :--- |
| `CHEMBL4835` | L-lactate dehydrogenase A chain | IC50 | > 100000.0 nM | `CHEMBL3352775` |

**Documents & Literature**:
- `CHEMBL3352775` (`PMID:25037916`, 2014): Identification of substituted 3-hydroxy-2-mercaptocyclohex-2-enones as potent inhibitors of human lactate dehydrogenase.
- **PubChem**: `CID:118708961`, assay_summary_count=`1`, active_assays=`0`
- **EuropePMC**: EuropePMC `query:CHEMBL3318512`: 1 hit(s) (PMID:36646658); EuropePMC `pmid:36646658` verified: Exploration of a Large Virtual Chemical Space: Identification of Potent Inhibitors of Lactate Dehydrogenase-A against Pancreatic Cancer.; EuropePMC `inchikey:RKBZJPCSUPCIEJ-UHFFFAOYSA-N`: 0 hit(s)

### 4. PK Reachability & Safety Assessment
- **Physicochemical & Exposure Limitation**: Exceeds Lipinski ALogP (`ALogP = 5.145`, 1 Ro5 violation; `MW = 324.45`, `TPSA = 37.30 A^2`, `QED = 0.8454`) with an acidic 3-hydroxycyclohex-2-en-1-one enol ring expected to ionize at pH 7.4, limiting unbound cellular exposure.
- **Structural Alerts & Bioactivity**: Zero RDKit PAINS/Brenk/Dundee/BMS/Glaxo alerts (`MLSMR: Ketone` only in ChEMBL). Tested inactive against human LDHA (`CHEMBL4835`, `IC50 > 100000.0 nM`, `CHEMBL3352775`, `PMID:25037916`) and indexed in `PMID:36646658` as a literature reference structure (`PMID:25037916` reports rat `F=45%` for an optimized series analog, not `CHEMBL3318512`).
- **PK & Target Gap**: Zero 15-PGDH, hERG, CYP, `%F`, `fu`, or human Cmax/PK data.