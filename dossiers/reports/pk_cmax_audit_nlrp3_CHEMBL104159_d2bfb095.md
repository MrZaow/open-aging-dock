<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL104159 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Cmax Audit: `CHEMBL104159` (Target: `nlrp3`)

**Verdict:** `PK_SAFETY_BLOCK`

#### 1. Human Clinical & Pharmacokinetic Evidence
- **ChEMBL Clinical Status**: `CHEMBL104159` (`max_phase = None`, `pref_name = None`, `oral = False`, `first_approval = None`, PubChem CID `44334473`).
- **ClinicalTrials.gov v2**: `0` studies found for `CHEMBL104159`.
- **OpenFDA Drug Labels**: `0` labels found for `CHEMBL104159`.
- **EuropePMC Search**: `0` direct `CHEMBL104159` PK publications; `0` human `Cmax`, `fu` (fraction unbound), `%F` (oral bioavailability), or plasma `t1/2` parameters reported.

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `401.51` Da | **ALogP**: `3.416` | **TPSA**: `49.77` A^2 | **HBD**: `1` | **HBA**: `4` | **RotB**: `0`
- **Lipinski Ro5 Violations**: `0` | **QED**: `0.735`
- **PAINS**: `none` | **Brenk**: `none`

#### 3. Safety Block Rationale & Verified ChEMBL Bioactivities
- **Structural & Reactivity Alerts (RDKit)**: PAINS = none; Brenk = none; PubChem `7 beta-Spirobenzocyclohexylhydromorphone` (`CID 44334473`).
- **Off-Target Pharmacology (ChEMBL)**: Morphinan ligand with potent `Mus musculus` `Mu-type opioid receptor` (`CHEMBL758127`: `Ki = 2.8 nM`, `pChEMBL = 8.55`), `Delta-type opioid receptor` (`CHEMBL753790`: `Ki = 8.3 nM`, `pChEMBL = 8.08`), and `Kappa-type opioid receptor` (`CHEMBL749569`: `Ki = 88.0 nM`, `pChEMBL = 7.06`) binding, plus functional guinea pig ileum inhibition (`CHEMBL687310`: `IC50 = 130.0 nM`, `pChEMBL = 6.89`; `CHEMBL744438`: `Max response = 42.0 %`), doc `CHEMBL1130152`, `PMID: 9301669` (J Med Chem 1997). Poses severe CNS opioid, respiratory depression, and dependence liabilities. Zero `nlrp3` bioactivity recorded.
