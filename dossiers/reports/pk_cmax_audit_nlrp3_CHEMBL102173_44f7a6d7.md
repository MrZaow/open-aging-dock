<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL102173 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Cmax Audit: `CHEMBL102173` (Target: `nlrp3`)

**Verdict:** `PK_SAFETY_BLOCK`

#### 1. Human Clinical & Pharmacokinetic Evidence
- **ChEMBL Clinical Status**: `CHEMBL102173` (`max_phase = None`, `pref_name = None`, `oral = False`, `first_approval = None`, PubChem CID `44334130`).
- **ClinicalTrials.gov v2**: `0` studies found for `CHEMBL102173`.
- **OpenFDA Drug Labels**: `0` labels found for `CHEMBL102173`.
- **EuropePMC Search**: `0` direct `CHEMBL102173` PK publications; `0` human `Cmax`, `fu` (fraction unbound), `%F` (oral bioavailability), or plasma `t1/2` parameters reported.

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `458.51` Da | **ALogP**: `4.397` | **TPSA**: `81.12` A^2 | **HBD**: `1` | **HBA**: `6` | **RotB**: `5`
- **Lipinski Ro5 Violations**: `0` | **QED**: `0.607`
- **PAINS**: `none` | **Brenk**: `none`

#### 3. Safety Block Rationale & Verified ChEMBL Bioactivities
- **Structural & Reactivity Alerts (RDKit)**: PAINS = none; Brenk = none.
- **Off-Target Pharmacology (ChEMBL)**: Potent `Homo sapiens` `Endothelin-1 receptor` (`ET-A`, `CHEMBL682365`: `IC50 = 2.2 nM`, `pChEMBL = 8.66`) and `Endothelin receptor type B` (`ET-B`, `CHEMBL670652`: `IC50 = 21.0 nM`, `pChEMBL = 7.68`; `ET-A/ET-B Ratio = 9.5` in `CHEMBL672284`), doc `CHEMBL1134926`, `PMID: 12372497` (Bioorg Med Chem Lett 2002). Dual ET-A/ET-B antagonism at single-digit nM potency carries class hepatotoxicity, teratogenicity, and hemodynamic liabilities. Zero `nlrp3` bioactivity recorded.
