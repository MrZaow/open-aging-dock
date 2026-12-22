<!-- task_key=pk_cmax_audit:cd38_CHEMBL97303 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Verdict & Executive Summary: `PK_SAFETY_BLOCK`
- **Candidate**: `cd38_CHEMBL97303` (`CHEMBL97303`, PubChem `CID:44327346`, InChIKey `YGHKMLLTCNZHJQ-UHFFFAOYSA-N`)
- **Target**: `cd38` | **ChEMBL Phase**: `max_phase=None` | **ClinicalTrials.gov**: 0 studies | **OpenFDA**: label=0, event=0
- **Human PK Parameters**: `0` human PK studies, `0` reported Cmax, `0` unbound fraction (`fu`), `0` oral bioavailability (`%F`).

### 2. RDKit Physicochemical & Structural Alert Profile
| Property | Value |
| :--- | :--- |
| Formula / MW | `C24H21F2N3` / `389.45 Da` |
| ALogP / TPSA | `4.547` / `36.75 A^2` |
| HBD / HBA / RotB | `1` / `2` / `6` |
| Lipinski Ro5 Violations / QED | `0` / `0.66` |
| RDKit PAINS / Brenk | `None` / `imine_1` |
| RDKit Dundee / ChEMBL Alerts | `imine` / `Dundee:imine` |

### 3. Live API Evidence (ChEMBL, PubChem, EuropePMC)
| Target ChEMBL ID | Target | Type | Value | Document |
| :--- | :--- | :--- | :--- | :--- |
| `CHEMBL4761` | C3a anaphylatoxin chemotactic receptor | IC50 | = 11410.0 nM | `CHEMBL1133826` |
| `CHEMBL372` | Homo sapiens | IC50 | = 3100.0 nM | `CHEMBL1133826` |
| `CHEMBL372` | Homo sapiens | IC50 | = 6500.0 nM | `CHEMBL1133826` |
| `CHEMBL4761` | C3a anaphylatoxin chemotactic receptor | Inhibition | = 44.0 % | `CHEMBL1133826` |
| `CHEMBL4761` | C3a anaphylatoxin chemotactic receptor | Inhibition | = 72.0 % | `CHEMBL1133826` |
| `CHEMBL4761` | C3a anaphylatoxin chemotactic receptor | Inhibition | = 73.0 % | `CHEMBL1133826` |

**Documents & Literature**:
- `CHEMBL1133826` (`PMID:11597407`, 2001): Design, synthesis, and biological activity of diiminoisoindolines as complement component 3a antagonists.
- **PubChem**: `CID:44327346`, assay_summary_count=`None`, active_assays=`0`
- **EuropePMC**: EuropePMC `query:CHEMBL97303`: 0 hit(s); EuropePMC `inchikey:YGHKMLLTCNZHJQ-UHFFFAOYSA-N`: 0 hit(s)

### 4. PK Reachability & Safety Assessment
- **Safety / Structural Alert Block**: Flagged by RDKit Brenk (`imine_1`) and RDKit/ChEMBL Dundee (`imine`) due to its exocyclic/endocyclic diiminoisoindoline imine motif, conferring chemical/hydrolytic instability and reactive-functionality concerns.
- **Off-Target Pharmacology**: In `CHEMBL1133826` (`PMID:11597407`), inhibited human C3a anaphylatoxin chemotactic receptor (`CHEMBL4761` / `CHEMBL372`) calcium mobilization (`IC50 = 3100.0 nM`), eosinophil chemotaxis (`IC50 = 6500.0 nM`), and neutrophil binding (`IC50 = 11410.0 nM`), and inhibited rat C3a wheal formation orally (`44%` at 15 mg/kg, `72%` at 30 mg/kg) and IP (`73%` at 30 mg/kg).
- **PK & Target Gap**: Zero CD38, hERG, human Cmax, `fu`, or `%F` data.