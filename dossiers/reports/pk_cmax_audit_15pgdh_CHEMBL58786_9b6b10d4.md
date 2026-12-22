<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL58786 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Verdict & Executive Summary: `PK_LOW_EXPOSURE`
- **Candidate**: `15pgdh_CHEMBL58786` (`CHEMBL58786`, PubChem `CID:135987661`, InChIKey `URLFXMFCXRJZKX-UHFFFAOYSA-N`)
- **Target**: `15pgdh` | **ChEMBL Phase**: `max_phase=None` | **ClinicalTrials.gov**: 0 studies | **OpenFDA**: label=0, event=0
- **Human PK Parameters**: `0` human PK studies, `0` reported Cmax, `0` unbound fraction (`fu`), `0` oral bioavailability (`%F`).

### 2. RDKit Physicochemical & Structural Alert Profile
| Property | Value |
| :--- | :--- |
| Formula / MW | `C22H22N2O` / `330.43 Da` |
| ALogP / TPSA | `5.03` / `36.36 A^2` |
| HBD / HBA / RotB | `1` / `3` / `3` |
| Lipinski Ro5 Violations / QED | `1` / `0.7315` |
| RDKit PAINS / Brenk | `None` / `None` |
| RDKit Dundee / ChEMBL Alerts | `None` / `None` |

### 3. Live API Evidence (ChEMBL, PubChem, EuropePMC)
| Target ChEMBL ID | Target | Type | Value | Document |
| :--- | :--- | :--- | :--- | :--- |
| `CHEMBL206` | Estrogen receptor | Ki | Not quantified (Inactive/None) | `CHEMBL1133877` |
| `CHEMBL242` | Estrogen receptor beta | Ki | Not quantified (Inactive/None) | `CHEMBL1133877` |

**Documents & Literature**:
- `CHEMBL1133877` (`PMID:11459665`, 2001): 2-Amino-4,6-diarylpyridines as novel ligands for the estrogen receptor.
- **PubChem**: `CID:135987661`, assay_summary_count=`2`, active_assays=`0`
- **EuropePMC**: EuropePMC `query:CHEMBL58786`: 0 hit(s); EuropePMC `inchikey:URLFXMFCXRJZKX-UHFFFAOYSA-N`: 0 hit(s)

### 4. PK Reachability & Safety Assessment
- **Lipophilicity & Exposure Limitation**: Violates Lipinski ALogP (`ALogP = 5.030`, 1 Ro5 violation; `MW = 330.43`, `TPSA = 36.36 A^2`, `QED = 0.7315`), predicting poor aqueous solubility and high nonspecific plasma protein binding.
- **Structural Alerts & Bioactivity**: Zero RDKit PAINS/Brenk/Dundee/BMS/Glaxo alerts and zero ChEMBL structural alerts. In ChEMBL (`CHEMBL1133877`, `PMID:11459665`), tested in Estrogen receptor alpha (`CHEMBL206`) and beta (`CHEMBL242`) displacement assays at `10e-5 M` (`10 uM`) and reported Inactive (no numeric Ki), though an analog in that series (`compound 19`) reached `ERalpha Ki = 20 nM`.
- **PK & Target Gap**: Zero 15-PGDH, hERG, CYP, `%F`, `fu`, or human Cmax/PK data.