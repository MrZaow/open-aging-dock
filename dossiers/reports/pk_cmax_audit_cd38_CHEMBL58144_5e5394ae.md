<!-- task_key=pk_cmax_audit:cd38_CHEMBL58144 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `cd38_CHEMBL58144` (`CHEMBL58144`, target `cd38`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase=None` (`pref_name=None`, `oral=False`, PubChem `CID 14809275`)
- **ClinicalTrials.gov v2**: `0` registered human clinical trials
- **OpenFDA Drug Labels**: `0` approved drug labels (only non-specific word collisions on generic synonyms)
- **Human PK Parameters**: `0` human PK, Cmax, fraction unbound (`fu`), or oral bioavailability (`%F`) records available.

### 2. RDKit Physicochemical & Structural Alert Profile
- MW=359.47 Da, ALogP=4.491, TPSA=37.27 A^2, HBD=1, HBA=2, RotB=2, Ro5 violations=0, QED=0.7318, PAINS=[none], Brenk=[none]

### 3. Verified ChEMBL / PubChem / EuropePMC Safety Evidence
- **Bioactivity & Off-Target Risk**: ChEMBL (`CHEMBL1124838`, `PMID:2362271`, J Med Chem 1990; PubChem `CID 14809275`) reports ultra-potent in vivo antagonism of the 5-HT-evoked reflex bradycardia (Bezold-Jarisch reflex) via the rat serotonin 3 (5-HT3) receptor (`CHEMBL2094116`, `CHEMBL617712`, `AID 6084`, `ID50 = 0.0051 mg.kg-1` = 5.1 ug/kg).
- **Safety Block Rationale**: Single-digit ug/kg in vivo serotonergic receptor antagonism combined with low TPSA (`37.27 A^2`) and high lipophilicity (`ALogP=4.491`) creates profound peripheral and CNS 5-HT3 off-target liability.
