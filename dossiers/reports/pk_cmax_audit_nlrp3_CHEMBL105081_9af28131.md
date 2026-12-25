<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL105081 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Cmax Audit: `CHEMBL105081` (Target: `nlrp3`)

**Verdict:** `PK_SAFETY_BLOCK`

#### 1. Human Clinical & Pharmacokinetic Evidence
- **ChEMBL Clinical Status**: `CHEMBL105081` (`max_phase = None`, `pref_name = None`, `oral = False`, `first_approval = None`, PubChem CID `44334847`).
- **ClinicalTrials.gov v2**: `0` studies found for `CHEMBL105081`.
- **OpenFDA Drug Labels**: `0` labels found for `CHEMBL105081`.
- **EuropePMC Search**: `0` direct `CHEMBL105081` PK publications; `0` human `Cmax`, `fu` (fraction unbound), `%F` (oral bioavailability), or plasma `t1/2` parameters reported.

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `457.57` Da | **ALogP**: `3.311` | **TPSA**: `70.0` A^2 | **HBD**: `2` | **HBA**: `5` | **RotB**: `2`
- **Lipinski Ro5 Violations**: `0` | **QED**: `0.7243`
- **PAINS**: `none` | **Brenk**: `none`

#### 3. Safety Block Rationale & Verified ChEMBL Bioactivities
- **Structural & Reactivity Alerts (RDKit)**: PAINS = none; Brenk = none; PubChem `7 alpha-Spirobenzocyclohexylnaltrexone` (`CID 44334847`).
- **Off-Target Pharmacology (ChEMBL)**: Extreme picomolar `Mus musculus` `Delta-type opioid receptor` (`CHEMBL753790`: `Ki = 0.0041 nM`) and sub-nanomolar `Mu-type opioid receptor` (`CHEMBL758127`: `Ki = 0.72 nM`, `pChEMBL = 9.14`) binding, plus `Kappa-type opioid receptor` (`CHEMBL749569`: `Ki = 147.0 nM`, `pChEMBL = 6.83`), doc `CHEMBL1130152`, `PMID: 9301669` (J Med Chem 1997). Severe CNS opioid off-target liability precludes chronic systemic dosing. Zero `nlrp3` bioactivity recorded.
