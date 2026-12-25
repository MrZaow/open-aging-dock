<!-- task_key=pk_cmax_audit:cd38_CHEMBL58005 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `cd38_CHEMBL58005` (`CHEMBL58005`, target `cd38`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase=None` (`pref_name=None`, `oral=False`, PubChem `CID 13656060`)
- **ClinicalTrials.gov v2**: `0` registered human clinical trials
- **OpenFDA Drug Labels**: `0` approved drug labels (only non-specific word collisions on generic synonyms)
- **Human PK Parameters**: `0` human PK, Cmax, fraction unbound (`fu`), or oral bioavailability (`%F`) records available.

### 2. RDKit Physicochemical & Structural Alert Profile
- MW=306.37 Da, ALogP=2.147, TPSA=59.28 A^2, HBD=1, HBA=3, RotB=1, Ro5 violations=0, QED=0.8773, PAINS=[none], Brenk=[none]

### 3. Verified ChEMBL / PubChem / EuropePMC Safety Evidence
- **Bioactivity & Cardiovascular Off-Target Risk**: ChEMBL (`CHEMBL1123633`, `PMID:2822927`, J Med Chem 1987; PubChem `CID 13656060`) documents inhibition of cAMP phosphodiesterase III (`CHEMBL2094125`, `CHEMBL759160`, `AID 157144`, `IC50 = 1200.0 nM`, `pChEMBL 5.92`) and potent in vivo positive inotropic activity in anesthetized dogs (`CHEMBL373`, `CHEMBL667242`, `AID 59307`, `ED50 = 0.05 mg.kg-1` i.v. for 50% increase in myocardial contractility `dP/dt max`).
- **Safety Block Rationale**: Potent systemic cardiac PDE3 inhibition and positive inotropy carry arrhythmogenic and cardiovascular mortality risk.
