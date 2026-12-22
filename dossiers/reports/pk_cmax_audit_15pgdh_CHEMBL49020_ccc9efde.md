<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL49020 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Verdict & Executive Summary: `PK_SAFETY_BLOCK`
- **Candidate**: `15pgdh_CHEMBL49020` (`CHEMBL49020`, PubChem `CID:10991220`, InChIKey `IOXUQFJVJZKHPO-UHFFFAOYSA-N`)
- **Target**: `15pgdh` | **ChEMBL Phase**: `max_phase=None` | **ClinicalTrials.gov**: 0 studies | **OpenFDA**: label=0, event=0
- **Human PK Parameters**: `0` human PK studies, `0` reported Cmax, `0` unbound fraction (`fu`), `0` oral bioavailability (`%F`).

### 2. RDKit Physicochemical & Structural Alert Profile
| Property | Value |
| :--- | :--- |
| Formula / MW | `C20H19N3O2` / `333.39 Da` |
| ALogP / TPSA | `2.874` / `65.2 A^2` |
| HBD / HBA / RotB | `2` / `2` / `5` |
| Lipinski Ro5 Violations / QED | `0` / `0.7053` |
| RDKit PAINS / Brenk | `None` / `hydantoin` |
| RDKit Dundee / ChEMBL Alerts | `hydantoin` / `Dundee:hydantoin` |

### 3. Live API Evidence (ChEMBL, PubChem, EuropePMC)
| Target ChEMBL ID | Target | Type | Value | Document |
| :--- | :--- | :--- | :--- | :--- |
| `CHEMBL218` | Cannabinoid receptor 1 | Displacement | = 64.0 % | `CHEMBL1135925` |
| `CHEMBL2362975` | No relevant target | CLIP | = 2.31 | `CHEMBL1135925` |

**Documents & Literature**:
- `CHEMBL1135925` (`PMID:11960486`, 2002): Exploration of the pharmacophore of 3-alkyl-5-arylimidazolidinediones as new CB(1) cannabinoid receptor ligands and potential antagonists: synthesis, lipophilicity, affinity, and molecular modeling.
- **PubChem**: `CID:10991220`, assay_summary_count=`2`, active_assays=`0`
- **EuropePMC**: EuropePMC `query:CHEMBL49020`: 0 hit(s); EuropePMC `inchikey:IOXUQFJVJZKHPO-UHFFFAOYSA-N`: 0 hit(s)

### 4. PK Reachability & Safety Assessment
- **Safety / Structural Alert & CNS Off-Target**: Flagged by RDKit Brenk (`hydantoin`) and RDKit/ChEMBL Dundee (`hydantoin`). Additionally, in `CHEMBL1135925` (`PMID:11960486`), displaced `[3H]-SR-141716A` at human Cannabinoid receptor 1 (`CHEMBL218`) by `64.0%` at `10 uM` (alongside RP-HPLC lipophilicity `CLIP = 2.31`), indicating micromolar CB1 off-target engagement on a hydantoin scaffold.
- **Physicochemical Profile**: `MW = 333.39`, `ALogP = 2.874`, `TPSA = 65.20 A^2`, `HBD = 2`, `HBA = 2`, `RotB = 5`, 0 Ro5 violations, `QED = 0.7053`.
- **PK & Target Gap**: Zero 15-PGDH, hERG, CYP, human Cmax, `fu`, or `%F` data.