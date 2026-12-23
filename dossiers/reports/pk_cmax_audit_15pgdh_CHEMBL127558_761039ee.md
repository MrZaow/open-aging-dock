<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL127558 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL127558` (`CHEMBL127558`)

**Target**: `15pgdh` | **Verdict**: `PK_SAFETY_BLOCK` | **Source**: `ChEMBL37 · MacBook-Air-de-Robin` (Catalog)

### 1. Clinical & Human PK Coverage
- **ChEMBL max_phase**: `None` | **ClinicalTrials.gov v2**: `0` studies | **OpenFDA Drug Label**: HTTP `404` (0 records)
- **EuropePMC identifier search**: `0` hits | **PubChem CID**: `3064813`
- **Human PK parameters**: `0` verified human `Cmax`, `fu`, `%F`, `AUC`, or `t1/2` values available.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: 332.36 Da | **ALogP**: 3.467 | **TPSA**: 59.5 A^2
- **HBD**: 0 | **HBA**: 4 | **RotB**: 4 | **Ro5 violations**: 0 | **QED**: 0.6865
- **InChIKey**: `SLNDCNUKPLAIJS-UHFFFAOYSA-N`
- **Structural alerts**: PAINS = none (0); Brenk = phthalimide

### 3. Verified ChEMBL / PubChem Bioactivity & Safety Evidence
- 14 ChEMBL activities in `CHEMBL1123920` (PMID:3806620, J Med Chem 1987):
  - `Rattus norvegicus` (`CHEMBL376`, Ames test across TA98/TA100/TA1535/TA1538, mean revertants): without S-9 `6.0` (0.005 mg/plate), `9.0` (0.015), `12.0` (0.05), `43.0` (0.15), `155.0` (0.5 mg/plate); with S-9 `5.0`, `7.0`, `7.0`, `8.0`, `45.0`.
  - `Cysteinyl leukotriene receptor` (`CHEMBL2094254`): `88.0 %` inhibition of LTD4-induced bronchospasm in guinea pig at 50 mg/kg i.d.; `26.0 %` inhibition of ovalbumin-induced bronchospasm (`CHEMBL369`) at 50 mg/kg i.d.; `5-lipoxygenase` (`CHEMBL312`) `<50.0 %` at 100 uM.
- **Safety block rationale**: RDKit `Brenk: phthalimide` alert plus a >25-fold dose-dependent Ames revertant increase (6.0 to 155.0 without S-9) indicating genotoxic liability.
