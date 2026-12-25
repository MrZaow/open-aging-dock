<!-- task_key=pk_cmax_audit:cd38_CHEMBL101642 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `cd38_CHEMBL101642` (`CHEMBL101642`, target `cd38`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase=None` (`pref_name=None`, `oral=False`, PubChem `CID 44332830`)
- **ClinicalTrials.gov v2**: `0` registered human clinical trials
- **OpenFDA Drug Labels**: `0` approved drug labels (only non-specific word collisions on generic synonyms)
- **Human PK Parameters**: `0` human PK, Cmax, fraction unbound (`fu`), or oral bioavailability (`%F`) records available.

### 2. RDKit Physicochemical & Structural Alert Profile
- MW=410.41 Da, ALogP=2.579, TPSA=109.85 A^2, HBD=1, HBA=6, RotB=4, Ro5 violations=0, QED=0.6623, PAINS=[none], Brenk=[phthalimide]

### 3. Verified ChEMBL / PubChem / EuropePMC Safety Evidence
- **Bioactivity & Reactive Mechanism**: ChEMBL (`CHEMBL1133055`, `PMID:10636236`, Bioorg Med Chem Lett 2000) documents mechanism-based inhibition of human neutrophil elastase (`CHEMBL248`, `CHEMBL674799`, PubChem `AID 67485`, `kobs/[I] = 25000.0 M-1`) and serine protease chymotrypsin (`CHEMBL802346`, `AID 200542`, `kobs/[I] = 3300.0 M-1`; selectivity ratio `7.6` in `CHEMBL847446`, `AID 231145`).
- **Safety Block Rationale**: Carries an RDKit Brenk `phthalimide` alert on a reactive 2-[(alkylsulfonyl)oxy]-1H-isoindole-1,3-dione warhead that irreversibly modifies serine proteases, causing non-selective covalent off-target liability incompatible with chronic longevity dosing.
