<!-- task_key=pk_cmax_audit:cd38_CHEMBL105277 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `cd38_CHEMBL105277` (`CHEMBL105277`, target `cd38`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase=None` (`pref_name=None`, `oral=False`, PubChem `CID 10526211`)
- **ClinicalTrials.gov v2**: `0` registered human clinical trials
- **OpenFDA Drug Labels**: `0` approved drug labels (only non-specific word collisions on generic synonyms)
- **Human PK Parameters**: `0` human PK, Cmax, fraction unbound (`fu`), or oral bioavailability (`%F`) records available.

### 2. RDKit Physicochemical & Structural Alert Profile
- MW=421.54 Da, ALogP=3.861, TPSA=69.72 A^2, HBD=1, HBA=4, RotB=4, Ro5 violations=0, QED=0.7614, PAINS=[none], Brenk=[phthalimide]

### 3. Verified ChEMBL / PubChem / EuropePMC Safety Evidence
- **Bioactivity & Cytotoxicity**: ChEMBL (`CHEMBL1133612`, `PMID:10956214`, J Med Chem 2000; PubChem `CID 10526211`) shows pan-tumor cytotoxicity across all 10 tested cell-line assays: A549 lung `IC50 = 850.0 nM` (`CHEMBL823133`, `AID 221330`), L1210 murine leukemia `984.0 nM` sensitive / `1530.0 nM` resistant (`CHEMBL386`, `AID 99359`/`AID 99358`), MCF7/D40 breast `1000.0-1700.0 nM` (`CHEMBL387`, `AID 103420`/`AID 103419`/`AID 103421`), WiDr colon `1200.0-1500.0 nM` (`CHEMBL614647`, `AID 216435`/`AID 216434`), and UACC-375 melanoma / OVCAR-3 ovarian `4273.0 nM` (`AID 107214`, `AID 223628`).
- **Safety Block Rationale**: Carries a Brenk `phthalimide` alert and sub-micromolar to low-micromolar cytotoxicity (tetrahydroazonafide DNA-intercalator series), precluding non-oncology longevity use.
