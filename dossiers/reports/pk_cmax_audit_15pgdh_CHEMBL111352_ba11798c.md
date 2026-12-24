<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL111352 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit: `15pgdh_CHEMBL111352` (`CHEMBL111352`)

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase = None` (`pref_name = None`, PubChem CID `11795165`)
- **ClinicalTrials.gov v2**: `0` registered trials (`NCT` count = 0)
- **OpenFDA Drug Labels**: `0` approved FDA labels
- **Human PK Parameters**: 0 human clinical PK, Cmax, fu, or human %F records. No hERG assay is recorded in ChEMBL.

### 2. RDKit Physicochemical & Structural Alerts
- **InChIKey**: `XHPINUDVJRMCQH-UHFFFAOYSA-N`
- **Descriptors**: `MW = 398.5`, `ALogP = 5.04`, `TPSA = 46.34 A^2`, `HBD = 0`, `HBA = 5`, `RotB = 4`, `Ro5 violations = 1`, `QED = 0.6174`
- **PAINS / Brenk Alerts**: PAINS = `None`; Brenk = `None`

### 3. Verified ChEMBL Bioactivities & EuropePMC Literature
- `5-hydroxytryptamine receptor 2A` [Rattus norvegicus]: `Ki = 6.761 nM` (pChEMBL=8.17) (`CHEMBL1135402, PMID:11754579`)
- `5-hydroxytryptamine receptor 2A` [Rattus norvegicus]: `pA2 ND` (`CHEMBL1135402, PMID:11754579`)
- `5-hydroxytryptamine receptor 2B` [Rattus norvegicus]: `pA2 ND` (`CHEMBL1135402, PMID:11754579`)
- `5-hydroxytryptamine receptor 2C` [Homo sapiens]: `Ki = 69.18 nM` (pChEMBL=7.16) (`CHEMBL1135402, PMID:11754579`)
- `Serotonin receptor 2a and 2b (5HT2A and 5HT2B)` [Rattus norvegicus]: `Ratio ND` (`CHEMBL1135402, PMID:11754579`)
- `Serotonin receptor 2a and 2c (5HT2A and 5HT2C)` [Rattus norvegicus]: `Ratio = 10.0` (`CHEMBL1135402, PMID:11754579`)
- `5-hydroxytryptamine receptor 2A` [Rattus norvegicus]: `Ki = 6.761 nM` (pChEMBL=8.17) (`CHEMBL1133626, PMID:10966742`)
- Via `CHEMBL541842`: `D(1A) dopamine receptor` [Rattus norvegicus]: `Ki = 134.9 nM` (`CHEMBL1132312`)
- Via `CHEMBL541842`: `D(2) dopamine receptor` [Rattus norvegicus]: `Ki = 43.65 nM` (`CHEMBL1132312`)
- Via `CHEMBL541842`: `5-hydroxytryptamine receptor 2A` [Rattus norvegicus]: `Ki = 6.761 nM` (`CHEMBL1132312`)
- Via `CHEMBL541842`: `Mus musculus` [Mus musculus]: `ED50 = 0.5 mg.kg-1` (`CHEMBL1132312`)
- Via `CHEMBL541842`: `Mus musculus` [Mus musculus]: `ED50 > 2.0 mg.kg-1` (`CHEMBL1132312`)

**EuropePMC References**:
- `PMID:11754579` (2002): New serotonin 5-HT(2A), 5-HT(2B), and 5-HT(2C) receptor antagonists: synthesis, pharmacology, 3D-QSAR, and molecular modeling of (aminoalkyl)benzo and heterocycloalkanones.
- `PMID:10966742` (2000): GRid-INdependent descriptors (GRIND): a novel class of alignment-independent three-dimensional molecular descriptors.

### 4. PK-Guided Safety Verdict (`PK_SAFETY_BLOCK`)
Potent nanomolar serotonergic/dopaminergic GPCR off-target profile: rat 5-HT2A `Ki = 6.761 nM` (`pChEMBL = 8.17`, `CHEMBL1135402`, `PMID:11754579`; `CHEMBL1133626`, `PMID:10966742`), human 5-HT2C `Ki = 69.18 nM` (`pChEMBL = 7.16`), and via duplicate/parent entry `CHEMBL541842` (PubChem CID 11795165) rat D2 `Ki = 43.65 nM`, D1A `Ki = 134.9 nM`, and mouse CNS antipsychotic `ED50 = 0.5 mg/kg` (`CHEMBL1132312`, `PMID:10425088`).