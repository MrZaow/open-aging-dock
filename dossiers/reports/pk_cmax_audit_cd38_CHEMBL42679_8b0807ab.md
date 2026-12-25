<!-- task_key=pk_cmax_audit:cd38_CHEMBL42679 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `cd38_CHEMBL42679` (`CHEMBL42679`, target `cd38`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase=None` (`pref_name=None`, `oral=False`, PubChem `CID 14570041`)
- **ClinicalTrials.gov v2**: `0` registered human clinical trials
- **OpenFDA Drug Labels**: `0` approved drug labels (only non-specific word collisions on generic synonyms)
- **Human PK Parameters**: `0` human PK, Cmax, fraction unbound (`fu`), or oral bioavailability (`%F`) records available.

### 2. RDKit Physicochemical & Structural Alert Profile
- MW=395.44 Da, ALogP=3.078, TPSA=80.75 A^2, HBD=0, HBA=5, RotB=5, Ro5 violations=0, QED=0.6204, PAINS=[none], Brenk=[phthalimide]

### 3. Verified ChEMBL / PubChem / EuropePMC Safety Evidence
- **Bioactivity & Covalent Reactivity**: ChEMBL (`CHEMBL1124533`, `PMID:2738894`, J Med Chem 1989; PubChem `CID 14570041`) confirms irreversible inactivation of human leukocyte (neutrophil) elastase (`CHEMBL248`, `CHEMBL705710`, `AID 99444`) with catalytic inactivation rate constant `Kobs/[I] = 1580.0 M-1 s-1`.
- **Safety Block Rationale**: Contains an RDKit Brenk `phthalimide` alert on a reactive N-sulfonyloxy-succinimide warhead that covalently acylates/inactivates serine proteases, creating unacceptable off-target reactivity and toxicity risk.
