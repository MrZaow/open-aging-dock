<!-- task_key=pk_cmax_audit:cd38_CHEMBL104179 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `cd38_CHEMBL104179` (`CHEMBL104179`, target `cd38`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase=None` (`pref_name=None`, `oral=False`, PubChem `CID 44334474`)
- **ClinicalTrials.gov v2**: `0` registered human clinical trials
- **OpenFDA Drug Labels**: `0` approved drug labels (only non-specific word collisions on generic synonyms)
- **Human PK Parameters**: `0` human PK, Cmax, fraction unbound (`fu`), or oral bioavailability (`%F`) records available.

### 2. RDKit Physicochemical & Structural Alert Profile
- MW=417.51 Da, ALogP=2.53, TPSA=70.0 A^2, HBD=2, HBA=5, RotB=0, Ro5 violations=0, QED=0.6895, PAINS=[none], Brenk=[none]

### 3. Verified ChEMBL / PubChem / EuropePMC Safety Evidence
- **Bioactivity & Off-Target Risk**: ChEMBL (`CHEMBL1130152`, `PMID:9301669`, J Med Chem 1997; PubChem `CID 44334474`, `7 beta-Spirobenzocyclohexyloxymorphone`) confirms potent opioid receptor binding: Delta-type opioid receptor `Ki = 4.6 nM` (`pChEMBL 8.34`, `CHEMBL3222`, `CHEMBL753790`, `AID 149094`), Mu-type opioid receptor `Ki = 18.0 nM` (`pChEMBL 7.75`, `CHEMBL2858`, `CHEMBL758127`, `AID 151270`), Kappa `Ki > 1000.0 nM` (`CHEMBL4329`), and functional agonist potency `IC50 = 24.0 nM` in mouse vas deferens (`CHEMBL375`, `AID 138336`) and `IC50 = 183.0 nM` in guinea pig ileum (`CHEMBL369`, `AID 78856`).
- **Safety Block Rationale**: Single-digit nanomolar Mu/Delta opioid agonism carries severe CNS depression, respiratory depression, and dependence liabilities.
