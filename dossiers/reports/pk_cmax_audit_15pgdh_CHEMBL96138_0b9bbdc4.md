<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL96138 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL96138` (`CHEMBL96138`)

**Target**: `15pgdh` | **Verdict**: `PK_SAFETY_BLOCK` | **Source**: `ChEMBL37 · MacBook-Air-de-Robin` (Catalog)

### 1. Clinical & Human PK Coverage
- **ChEMBL max_phase**: `None` | **ClinicalTrials.gov v2**: `0` studies | **OpenFDA Drug Label**: HTTP `404` (0 records)
- **EuropePMC identifier search**: `0` hits | **PubChem CID**: `44327616`
- **Human PK parameters**: `0` verified human `Cmax`, `fu`, `%F`, `AUC`, or `t1/2` values available.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: 410.52 Da | **ALogP**: 4.759 | **TPSA**: 65.85 A^2
- **HBD**: 2 | **HBA**: 3 | **RotB**: 5 | **Ro5 violations**: 0 | **QED**: 0.6369
- **InChIKey**: `LHOJPONVWDSHCT-UHFFFAOYSA-N`
- **Structural alerts**: PAINS = none (0); Brenk = imine_1

### 3. Verified ChEMBL / PubChem Bioactivity & Safety Evidence
- 1 ChEMBL activity in `CHEMBL1133826` (PMID:11597407, Bioorg Med Chem Lett 2001):
  - `C3a anaphylatoxin chemotactic receptor` (`CHEMBL4761`, human neutrophil binding assay): `IC50 = 32000.0 nM` (`pChEMBL = 4.50`).
- **Safety block rationale**: RDKit flags `Brenk: imine_1` on the unstabilized exocyclic imine, which is susceptible to aqueous hydrolysis generating reactive aldehyde/amine species and invalidating free-fraction stability.
