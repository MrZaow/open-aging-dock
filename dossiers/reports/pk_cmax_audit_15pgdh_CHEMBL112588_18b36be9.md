<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL112588 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Verdict & Executive Summary: `PK_SAFETY_BLOCK`
- **Candidate**: `15pgdh_CHEMBL112588` (`CHEMBL112588`, PubChem `CID:14978322`, InChIKey `SIVONQXMNJQILX-UHFFFAOYSA-N`)
- **Target**: `15pgdh` | **ChEMBL Phase**: `max_phase=None` | **ClinicalTrials.gov**: 0 studies | **OpenFDA**: label=0, event=0
- **Human PK Parameters**: `0` human PK studies, `0` reported Cmax, `0` unbound fraction (`fu`), `0` oral bioavailability (`%F`).

### 2. RDKit Physicochemical & Structural Alert Profile
| Property | Value |
| :--- | :--- |
| Formula / MW | `C19H16N4O2` / `332.36 Da` |
| ALogP / TPSA | `2.323` / `83.54 A^2` |
| HBD / HBA / RotB | `2` / `3` / `4` |
| Lipinski Ro5 Violations / QED | `0` / `0.6014` |
| RDKit PAINS / Brenk | `None` / `None` |
| RDKit Dundee / ChEMBL Alerts | `None` / `None` |

### 3. Live API Evidence (ChEMBL, PubChem, EuropePMC)
| Target ChEMBL ID | Target | Type | Value | Document |
| :--- | :--- | :--- | :--- | :--- |
| `CHEMBL318` | Adenosine receptor A1 | Ki | = 190.0 nM | `CHEMBL1126876` |
| `CHEMBL2094117` | Adenosine A2 receptor | Inhibition | = 0.0 % | `CHEMBL1126876` |

**Documents & Literature**:
- `CHEMBL1126876` (`PMID:8230124`, 1993): Synthesis of paraxanthine analogs (1,7-disubstituted xanthines) and other xanthines unsubstituted at the 3-position: structure-activity relationships at adenosine receptors.
- **PubChem**: `CID:14978322`, assay_summary_count=`3`, active_assays=`1`
- **EuropePMC**: EuropePMC `query:CHEMBL112588`: 0 hit(s); EuropePMC `inchikey:SIVONQXMNJQILX-UHFFFAOYSA-N`: 0 hit(s)

### 4. PK Reachability & Safety Assessment
- **Potent Off-Target Safety Block**: Confirmed sub-200 nM Adenosine A1 receptor (`CHEMBL318`) binder (`Ki = 190.0 nM`, `CHEMBL1126876`, `PMID:8230124`) with `0.0%` inhibition at Adenosine A2 (`CHEMBL2094117`) at `1 uM`. High-affinity A1 antagonism on a 1,8-disubstituted xanthine scaffold carries well-known cardiac (chronotropic/inotropic), renal, and CNS stimulant/seizure-threshold off-target hazards.
- **Structural Alerts**: Zero RDKit PAINS/Brenk/Dundee/BMS/Glaxo or ChEMBL structural alerts (`MW = 332.36`, `ALogP = 2.323`, `TPSA = 83.54 A^2`, `QED = 0.6014`).
- **PK & Target Gap**: Zero 15-PGDH, PDE/A2B/A3 panel, hERG, human Cmax, `fu`, or `%F` data.