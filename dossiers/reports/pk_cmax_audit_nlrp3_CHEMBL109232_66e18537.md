<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL109232 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Cmax Audit: `CHEMBL109232` (Target: `nlrp3`)

**Verdict:** `PK_SAFETY_BLOCK`

#### 1. Human Clinical & Pharmacokinetic Evidence
- **ChEMBL Clinical Status**: `CHEMBL109232` (`max_phase = None`, `pref_name = None`, `oral = False`, `first_approval = None`, PubChem CID `44338290`).
- **ClinicalTrials.gov v2**: `0` studies found for `CHEMBL109232`.
- **OpenFDA Drug Labels**: `0` labels found for `CHEMBL109232`.
- **EuropePMC Search**: `0` direct `CHEMBL109232` PK publications; `0` human `Cmax`, `fu` (fraction unbound), `%F` (oral bioavailability), or plasma `t1/2` parameters reported.

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `408.54` Da | **ALogP**: `4.244` | **TPSA**: `78.43` A^2 | **HBD**: `3` | **HBA**: `3` | **RotB**: `2`
- **Lipinski Ro5 Violations**: `0` | **QED**: `0.6405`
- **PAINS**: `none` | **Brenk**: `catechol`

#### 3. Safety Block Rationale & Verified ChEMBL Bioactivities
- **Structural & Reactivity Alerts (RDKit)**: Brenk alert `catechol` (2-hydroxyphenylamide ortho-hydroxy motif, metabolic/redox liability); PAINS = none; 4-azasteroid scaffold.
- **Off-Target Pharmacology (ChEMBL)**: Potent dual inhibition of `Homo sapiens` `3-oxo-5-alpha-steroid 4-dehydrogenase 2` (`CHEMBL805433`: `IC50 < 1.0 nM`) and `3-oxo-5-alpha-steroid 4-dehydrogenase 1` (`CHEMBL882394`: `IC50 = 12.9 nM`, `pChEMBL = 7.89`), doc `CHEMBL1128511`, `PMID: 7650670` (J Med Chem 1995). Major endocrine 5-alpha-reductase off-target liability plus Brenk `catechol` alert. Zero `nlrp3` bioactivity recorded.
