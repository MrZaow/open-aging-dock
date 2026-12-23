<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL4435127 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL4435127` (`CHEMBL4435127`)

**Target**: `15pgdh` | **Verdict**: `PK_SAFETY_BLOCK` | **Source**: `ChEMBL37` (Catalog)

### 1. Clinical & Human PK Coverage
- **ChEMBL max_phase**: `None` | **ClinicalTrials.gov v2**: `0` studies | **OpenFDA Drug Label**: HTTP `404` (0 records)
- **EuropePMC identifier search**: `0` hits | **PubChem CID**: `155510892`
- **Human PK parameters**: `0` verified human `Cmax`, `fu`, `%F`, `AUC`, or `t1/2` values available.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: 355.4 Da | **ALogP**: 3.417 | **TPSA**: 70.26 A^2
- **HBD**: 1 | **HBA**: 5 | **RotB**: 6 | **Ro5 violations**: 0 | **QED**: 0.6863
- **InChIKey**: `FEJHYRBVVQJOGE-UHFFFAOYSA-N`
- **Structural alerts**: PAINS = none (0); Brenk = triple_bond

### 3. Verified ChEMBL / PubChem Bioactivity & Safety Evidence
- 30 ChEMBL activities across `CHEMBL4350993` (PMID:31151057, Eur J Med Chem 2019) and `CHEMBL6127041` (PMID:39243456, Eur J Med Chem 2024):
  - Human recombinant `MAO-B` (`CHEMBL2039`): `IC50 = 1490.0 nM` (`pChEMBL = 5.83`, reversible inhibition; repeated in `CHEMBL6127041`).
  - Electric eel `AChE` (`CHEMBL4078`): `IC50 = 1740.0 nM` (`pChEMBL = 5.76`, mixed reversible inhibition).
  - Human recombinant `MAO-A` (`CHEMBL1951`): `IC50 = 24060.0 nM` (`pChEMBL = 4.62`, selectivity index 16.1).
  - Human `SH-SY5Y` (`CHEMBL614910`) MTT cell viability at 24 h: `87.34 %` (1 uM), `79.64 %` (5 uM), `69.17 %` (25 uM); ROS inhibition `68.3 %` (1 uM), `47.25 %` (5 uM), `41.04 %` (25 uM); experimental `LogP = 4.51`.
- **Safety block rationale**: Dual reactive propargyl ether (`Brenk: triple_bond`) alert coupled with low-micromolar MAO-B/AChE off-target activity and dose-dependent SH-SY5Y viability reduction.
