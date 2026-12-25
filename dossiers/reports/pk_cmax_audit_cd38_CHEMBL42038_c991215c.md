<!-- task_key=pk_cmax_audit:cd38_CHEMBL42038 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `cd38_CHEMBL42038` (`CHEMBL42038`, target `cd38`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase=None` (`pref_name=None`, `oral=False`, PubChem `CID 15489226`)
- **ClinicalTrials.gov v2**: `0` registered human clinical trials
- **OpenFDA Drug Labels**: `0` approved drug labels (only non-specific word collisions on generic synonyms)
- **Human PK Parameters**: `0` human PK, Cmax, fraction unbound (`fu`), or oral bioavailability (`%F`) records available.

### 2. RDKit Physicochemical & Structural Alert Profile
- MW=459.5 Da, ALogP=2.633, TPSA=101.73 A^2, HBD=1, HBA=6, RotB=3, Ro5 violations=0, QED=0.6045, PAINS=[none], Brenk=[none]

### 3. Verified ChEMBL / PubChem / EuropePMC Safety Evidence
- **Bioactivity & Cytotoxicity**: ChEMBL (`CHEMBL1131745`, `PMID:10397491`, Bioorg Med Chem Lett 1999; PubChem `CID 15489226`) documents sub-micromolar growth inhibition across 6 human tumor lines: ACHN renal `GI50 = 210.0 nM` (`CHEMBL614519`, `AID 10041`), HOP-62 lung `290.0 nM` (`CHEMBL614643`, `AID 81349`), UACC-62 melanoma `410.0 nM` (`CHEMBL614610`, `AID 214578`), DU-145 prostate `450.0 nM` (`CHEMBL613508`, `AID 57904`), OVCAR-8 ovarian `760.0 nM` (`CHEMBL612555`, `AID 147800`), and NCI/ADR-RES breast `790.0 nM` (`CHEMBL613829`, `AID 103921`).
- **Safety Block Rationale**: Potent cytotoxic camptothecin scaffold unsuitable for non-oncology dosing.
