<!-- task_key=pk_cmax_audit:cd38_CHEMBL39033 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `cd38_CHEMBL39033` (`CHEMBL39033`, target `cd38`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase=None` (`pref_name=None`, `oral=False`, PubChem `CID 21224938`)
- **ClinicalTrials.gov v2**: `0` registered human clinical trials
- **OpenFDA Drug Labels**: `0` approved drug labels (only non-specific word collisions on generic synonyms)
- **Human PK Parameters**: `0` human PK, Cmax, fraction unbound (`fu`), or oral bioavailability (`%F`) records available.

### 2. RDKit Physicochemical & Structural Alert Profile
- MW=447.52 Da, ALogP=3.345, TPSA=86.79 A^2, HBD=1, HBA=4, RotB=4, Ro5 violations=0, QED=0.6646, PAINS=[none], Brenk=[none]

### 3. Verified ChEMBL / PubChem / EuropePMC Safety Evidence
- **Bioactivity & Cytotoxicity**: ChEMBL (`CHEMBL1131388`, `PMID:9873387`, Bioorg Med Chem Lett 1998; PubChem `CID 21224938`) documents potent cytotoxicity against human cancer lines via MTT assay: A549 human lung carcinoma `IC50 = 440.0 nM` (`CHEMBL392`, `CHEMBL620425`, `AID 8666`), SK-OV-3 human ovarian adenocarcinoma `IC50 = 560.0 nM` (`CHEMBL614925`, `CHEMBL802029`, `AID 202502`), and K562 chronic myelogenous leukemia `IC50 = 4120.0 nM` (`CHEMBL385`, `CHEMBL700035`, `AID 94802`).
- **Safety Block Rationale**: Sub-micromolar antiproliferative cytotoxicity in a 4-phenyl-1-arylsulfonyl imidazolidinone antitumor series blocks any preventive or chronic geroprotective administration.
