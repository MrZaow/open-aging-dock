<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL113293 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit: `15pgdh_CHEMBL113293` (`CHEMBL113293`)

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase = None` (`pref_name = None`, PubChem CID `2845594`)
- **ClinicalTrials.gov v2**: `0` registered trials (`NCT` count = 0)
- **OpenFDA Drug Labels**: `0` approved FDA labels
- **Human PK Parameters**: 0 human clinical PK, Cmax, fu, or human %F records. No hERG assay is recorded in ChEMBL.

### 2. RDKit Physicochemical & Structural Alerts
- **InChIKey**: `SQJJIPWVYJPFNA-UHFFFAOYSA-N`
- **Descriptors**: `MW = 334.39`, `ALogP = 4.07`, `TPSA = 6.48 A^2`, `HBD = 0`, `HBA = 2`, `RotB = 4`, `Ro5 violations = 0`, `QED = 0.8315`
- **PAINS / Brenk Alerts**: PAINS = `None`; Brenk = `None`

### 3. Verified ChEMBL Bioactivities & EuropePMC Literature
- `Sigma non-opioid intracellular receptor 1` [Homo sapiens]: `Ki = 7.5 nM` (pChEMBL=8.12) (`CHEMBL1125220, PMID:1662725`)

**EuropePMC References**:
- `PMID:1662725` (1991): Novel 1-phenylpiperazine and 4-phenylpiperidine derivatives as high-affinity sigma ligands.

### 4. PK-Guided Safety Verdict (`PK_SAFETY_BLOCK`)
Single-digit nanomolar sigma receptor binding (`Ki = 7.5 nM`, `pChEMBL = 8.12`, `[3H]DTG` assay, `CHEMBL1125220`, `PMID:1662725`) combined with minimal polar surface area (`TPSA = 6.48 A^2`) and high lipophilicity (`ALogP = 4.07`) predicts high brain exposure and CNS sigma off-target liability.