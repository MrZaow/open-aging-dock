<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL9847 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `15pgdh_CHEMBL9847` (`CHEMBL9847`, target `15pgdh`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase=None` (`pref_name=None`, `oral=False`, PubChem `CID 21877034`)
- **ClinicalTrials.gov v2**: `0` registered human clinical trials
- **OpenFDA Drug Labels**: `0` approved drug labels (only non-specific word collisions on generic synonyms)
- **Human PK Parameters**: `0` human PK, Cmax, fraction unbound (`fu`), or oral bioavailability (`%F`) records available.

### 2. RDKit Physicochemical & Structural Alert Profile
- MW=325.41 Da, ALogP=2.674, TPSA=54.88 A^2, HBD=2, HBA=5, RotB=7, Ro5 violations=0, QED=0.7687, PAINS=[none], Brenk=[Aliphatic_long_chain]

### 3. Verified ChEMBL / PubChem / EuropePMC Safety Evidence
- **Bioactivity & Off-Target Risk**: ChEMBL records `pKB = 8.0` (~10 nM) antagonism of carbaprostacyclin-stimulated cAMP accumulation in human SH-SY5Y neuroblastoma cells (`CHEMBL614910`, assay `CHEMBL801956`, PubChem `AID 201474`), reported in `CHEMBL1146672` (`PMID:15013022`, Bioorg Med Chem Lett 2004: *Discovery and SAR development of 2-(phenylamino) imidazolines as prostacyclin receptor antagonists*).
- **Safety Block Rationale**: Potent nanomolar antagonism of the human prostacyclin (IP) receptor disrupts vascular and platelet homeostasis, posing unacceptable cardiovascular/thrombotic off-target risk alongside a Brenk `Aliphatic_long_chain` alert and zero human PK/safety data.
