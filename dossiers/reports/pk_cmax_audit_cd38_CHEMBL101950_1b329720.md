<!-- task_key=pk_cmax_audit:cd38_CHEMBL101950 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `cd38_CHEMBL101950` (`CHEMBL101950`, target `cd38`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase=None` (`pref_name=None`, `oral=False`, PubChem `CID 464882`)
- **ClinicalTrials.gov v2**: `0` registered human clinical trials
- **OpenFDA Drug Labels**: `0` approved drug labels (only non-specific word collisions on generic synonyms)
- **Human PK Parameters**: `0` human PK, Cmax, fraction unbound (`fu`), or oral bioavailability (`%F`) records available.

### 2. RDKit Physicochemical & Structural Alert Profile
- MW=413.42 Da, ALogP=3.154, TPSA=74.57 A^2, HBD=2, HBA=4, RotB=3, Ro5 violations=0, QED=0.6902, PAINS=[none], Brenk=[none]

### 3. Verified ChEMBL / PubChem / EuropePMC Safety Evidence
- **Bioactivity & Antimicrobial Potency**: ChEMBL (`CHEMBL1128492`, `PMID:7636859`, J Med Chem 1995; PubChem `CID 464882`, CAS `108138-21-2`) shows broad-spectrum antibacterial MICs: *E. coli* `0.2 ug.mL-1` (`CHEMBL354`, `CHEMBL676794`, `AID 69490`), *M. fortuitum* `0.25 ug.mL-1` (`CHEMBL614983`, `AID 143596`), *S. aureus* `0.4 ug.mL-1` (`CHEMBL352`, `AID 203132`), *P. aeruginosa* `0.8 ug.mL-1` (`CHEMBL348`, `AID 163111`), *S. pyogenes* `0.8 ug.mL-1` (`CHEMBL356`, `AID 209769`), and *M. smegmatis* `1.0 ug.mL-1` (`CHEMBL613088`, `AID 143597`). Measured ChEMBL physicochemical values: `pKa1=5.97`, `pKa2=8.56`, `CLogP=4.7`, `LogD=-1.11`.
- **Safety Block Rationale**: Systemic broad-spectrum fluoroquinolone activity induces gut microbiome depletion, antimicrobial resistance selection, and fluoroquinolone class toxicities.
