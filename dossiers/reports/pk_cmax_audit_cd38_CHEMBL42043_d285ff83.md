<!-- task_key=pk_cmax_audit:cd38_CHEMBL42043 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `cd38_CHEMBL42043` (`CHEMBL42043`, target `cd38`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase=None` (`pref_name=None`, `oral=False`, PubChem `CID 136079584`)
- **ClinicalTrials.gov v2**: `0` registered human clinical trials
- **OpenFDA Drug Labels**: `0` approved drug labels (only non-specific word collisions on generic synonyms)
- **Human PK Parameters**: `0` human PK, Cmax, fraction unbound (`fu`), or oral bioavailability (`%F`) records available.

### 2. RDKit Physicochemical & Structural Alert Profile
- MW=420.42 Da, ALogP=2.305, TPSA=118.72 A^2, HBD=2, HBA=7, RotB=3, Ro5 violations=0, QED=0.6242, PAINS=[none], Brenk=[none]

### 3. Verified ChEMBL / PubChem / EuropePMC Safety Evidence
- **Bioactivity & Cytotoxicity**: ChEMBL (`CHEMBL1131745`, `PMID:10397491`, Bioorg Med Chem Lett 1999; PubChem `CID 136079584`) shows cytotoxic growth inhibition across 7/7 human cancer cell lines: ACHN renal `GI50 = 1000.0 nM` (`CHEMBL614519`, `AID 10041`), DU-145 prostate `2000.0 nM` (`CHEMBL613508`, `AID 57904`), OVCAR-8 ovarian `3500.0 nM` (`CHEMBL612555`, `AID 147800`), SF-268 CNS `4000.0 nM` (`CHEMBL613977`, `AID 200780`), HOP-62 lung `4000.0 nM` (`CHEMBL614643`, `AID 81349`), NCI/ADR-RES breast `5000.0 nM` (`CHEMBL613829`, `AID 103921`), and UACC-62 melanoma `7500.0 nM` (`CHEMBL614610`, `AID 214578`).
- **Safety Block Rationale**: Cytotoxic camptothecin derivative unsuitable for chronic preventive dosing.
