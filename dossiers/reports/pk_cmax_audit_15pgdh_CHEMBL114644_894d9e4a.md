<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL114644 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit: `15pgdh_CHEMBL114644` (`CHEMBL114644`)

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase = None` (`pref_name = None`, PubChem CID `10758743`)
- **ClinicalTrials.gov v2**: `0` registered trials (`NCT` count = 0)
- **OpenFDA Drug Labels**: `0` approved FDA labels
- **Human PK Parameters**: 0 human clinical PK, Cmax, fu, or human %F records. No hERG assay is recorded in ChEMBL.

### 2. RDKit Physicochemical & Structural Alerts
- **InChIKey**: `KIDRVLWOPFGWLW-UHFFFAOYSA-N`
- **Descriptors**: `MW = 329.45`, `ALogP = 3.87`, `TPSA = 31.92 A^2`, `HBD = 1`, `HBA = 2`, `RotB = 3`, `Ro5 violations = 0`, `QED = 0.7399`
- **PAINS / Brenk Alerts**: PAINS = `None`; Brenk = `triple_bond`

### 3. Verified ChEMBL Bioactivities & EuropePMC Literature
- `Glutamate receptor ionotropic, NMDA 1` [Homo sapiens]: `IC50 > 100000.0 nM` (`CHEMBL1133639, PMID:10978188`)
- `Glutamate receptor ionotropic, NMDA 1` [Homo sapiens]: `IC50 = 380.0 nM` (pChEMBL=6.42) (`CHEMBL1133639, PMID:10978188`)
- `Glutamate receptor ionotropic, NMDA 1` [Homo sapiens]: `IC50 > 100000.0 nM` (`CHEMBL1133639, PMID:10978188`)
- `Glutamate NMDA receptor; GRIN1/GRIN2B` [Homo sapiens]: `IC50 = 380.0 nM` (pChEMBL=6.42) (`CHEMBL5360654, PMID:37580890`)
- `Glutamate receptor ionotropic, NMDA 2B` [Homo sapiens]: `Ki = 11.0 nM` (pChEMBL=7.96) (`CHEMBL5360654, PMID:37580890`)
- `Sigma non-opioid intracellular receptor 1` [Cavia porcellus]: `Ki = 26.0 nM` (pChEMBL=7.58) (`CHEMBL5360654, PMID:37580890`)
- `Sigma intracellular receptor 2` [Rattus norvegicus]: `Ki = 11.0 nM` (pChEMBL=7.96) (`CHEMBL5360654, PMID:37580890`)
- `No relevant target`: `LogD = 4.17` (`CHEMBL5360654, PMID:37580890`)

**EuropePMC References**:
- `PMID:37580890` (2023): Indazole as a Phenol Bioisostere: Structure-Affinity Relationships of GluN2B-Selective NMDA Receptor Antagonists.
- `PMID:10978188` (2000): Subtype-selective N-methyl-D-aspartate receptor antagonists: synthesis and biological evaluation of 1-(heteroarylalkynyl)-4-benzylpiperidines.

### 4. PK-Guided Safety Verdict (`PK_SAFETY_BLOCK`)
Triple nanomolar CNS receptor affinity (`GluN2B Ki = 11.0 nM`, `pChEMBL = 7.96`; `Sigma-2 Ki = 11.0 nM`, `pChEMBL = 7.96`; `Sigma-1 Ki = 26.0 nM`, `pChEMBL = 7.58`; functional `GRIN1/GRIN2B IC50 = 380.0 nM`, `LogD = 4.17`, `CHEMBL5360654`, `CHEMBL1133639`, `PMID:37580890`, `PMID:10978188`) plus RDKit Brenk `triple_bond` alert.