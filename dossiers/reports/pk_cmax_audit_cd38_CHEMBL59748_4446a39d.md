<!-- task_key=pk_cmax_audit:cd38_CHEMBL59748 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `cd38_CHEMBL59748` (`CHEMBL59748`, target `cd38`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase=None` (`pref_name=None`, `oral=False`, PubChem `CID 44303712`)
- **ClinicalTrials.gov v2**: `0` registered human clinical trials
- **OpenFDA Drug Labels**: `0` approved drug labels (only non-specific word collisions on generic synonyms)
- **Human PK Parameters**: `0` human PK, Cmax, fraction unbound (`fu`), or oral bioavailability (`%F`) records available.

### 2. RDKit Physicochemical & Structural Alert Profile
- MW=363.35 Da, ALogP=3.427, TPSA=75.44 A^2, HBD=1, HBA=4, RotB=2, Ro5 violations=0, QED=0.7081, PAINS=[none], Brenk=[beta-keto/anhydride]

### 3. Verified ChEMBL / PubChem / EuropePMC Safety Evidence
- **Bioactivity & Off-Target Risk**: ChEMBL (`CHEMBL1125134`, `PMID:2113951`, J Med Chem 1990; PubChem `CID 44303712`) demonstrates dual arachidonic-acid pathway inhibition in rat RBL-1 cells: 5-lipoxygenase `IC50 = 2800.0 nM` (`CHEMBL312`, `CHEMBL619928`, `AID 6824`), cyclooxygenase `IC50 = 7200.0 nM` (`CHEMBL2095157`, `CHEMBL760771`, `AID 160880`), and in vivo oral anti-inflammatory activity (`43.0 %` inhibition of rat foot edema at `33 mg/kg po`, `CHEMBL376`, `CHEMBL800091`, `AID 193937`).
- **Safety Block Rationale**: Orally active dual COX/5-LOX NSAID pharmacology coupled with an RDKit Brenk `beta-keto/anhydride` reactive alert carries GI, renal, cardiovascular, and electrophilic toxicity risks.
