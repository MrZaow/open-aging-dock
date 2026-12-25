<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL108625 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Cmax Audit: `CHEMBL108625` (Target: `nlrp3`)

**Verdict:** `PK_SAFETY_BLOCK`

#### 1. Human Clinical & Pharmacokinetic Evidence
- **ChEMBL Clinical Status**: `CHEMBL108625` (`max_phase = None`, `pref_name = None`, `oral = False`, `first_approval = None`, PubChem CID `44338164`).
- **ClinicalTrials.gov v2**: `0` studies found for `CHEMBL108625`.
- **OpenFDA Drug Labels**: `0` labels found for `CHEMBL108625`.
- **EuropePMC Search**: `0` direct `CHEMBL108625` PK publications; `0` human `Cmax`, `fu` (fraction unbound), `%F` (oral bioavailability), or plasma `t1/2` parameters reported.

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `426.99` Da | **ALogP**: `5.192` | **TPSA**: `58.2` A^2 | **HBD**: `2` | **HBA**: `2` | **RotB**: `2`
- **Lipinski Ro5 Violations**: `1` | **QED**: `0.683`
- **PAINS**: `none` | **Brenk**: `none`

#### 3. Safety Block Rationale & Verified ChEMBL Bioactivities
- **Structural & Reactivity Alerts (RDKit)**: PAINS = none; Brenk = none; 1 Lipinski Ro5 violation (`ALogP = 5.192 > 5`); 4-azasteroid scaffold.
- **Off-Target Pharmacology (ChEMBL)**: Potent dual inhibition of `Homo sapiens` `3-oxo-5-alpha-steroid 4-dehydrogenase 2` (`CHEMBL805433`: `IC50 = 0.1 nM`, `pChEMBL = 10.00`) and `3-oxo-5-alpha-steroid 4-dehydrogenase 1` (`CHEMBL882394`: `IC50 = 18.2 nM`, `pChEMBL = 7.74`), doc `CHEMBL1128511`, `PMID: 7650670` (J Med Chem 1995). Major endocrine 5-alpha-reductase off-target liability plus elevated lipophilicity (`ALogP = 5.192`). Zero `nlrp3` bioactivity recorded.
