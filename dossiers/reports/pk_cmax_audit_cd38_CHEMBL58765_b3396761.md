<!-- task_key=pk_cmax_audit:cd38_CHEMBL58765 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `cd38_CHEMBL58765` (`CHEMBL58765`, target `cd38`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase=None` (`pref_name=None`, `oral=False`, PubChem `CID 22619858`)
- **ClinicalTrials.gov v2**: `0` registered human clinical trials
- **OpenFDA Drug Labels**: `0` approved drug labels (only non-specific word collisions on generic synonyms)
- **Human PK Parameters**: `0` human PK, Cmax, fraction unbound (`fu`), or oral bioavailability (`%F`) records available.

### 2. RDKit Physicochemical & Structural Alert Profile
- MW=429.4 Da, ALogP=4.894, TPSA=80.24 A^2, HBD=1, HBA=5, RotB=3, Ro5 violations=0, QED=0.641, PAINS=[none], Brenk=[none]

### 3. Verified ChEMBL / PubChem / EuropePMC Safety Evidence
- **Bioactivity & Off-Target Risk**: ChEMBL (`CHEMBL1133064`, `PMID:10969986`, Bioorg Med Chem Lett 2000; PubChem `CID 22619858`) documents high-affinity binding to cloned human HEK293 serotonin GPCRs: 5-HT2C (`CHEMBL225`, `CHEMBL617757`, `AID 5659`, `Ki = 3.162 nM`, `pChEMBL 8.50`), 5-HT2B (`CHEMBL1833`, `CHEMBL617786`, `AID 5783`, `Ki = 125.89 nM`, `pChEMBL 6.90`), and 5-HT2A (`CHEMBL224`, `CHEMBL616879`, `AID 5428`, `Ki = 398.11 nM`, `pChEMBL 6.40`), plus in vivo rat CNS activity reversing mCPP-induced hypolocomotion (`CHEMBL376`, `CHEMBL785889`, `AID 182807`, `ID50 = 1.2 mg.kg-1` i.p.).
- **Safety Block Rationale**: Single-digit nanomolar human 5-HT2C potency and 125.89 nM 5-HT2B engagement pose unacceptable CNS and cardiac valvulopathy/serotonergic off-target risks.
