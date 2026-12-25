<!-- task_key=pk_cmax_audit:hsd11b1_CHEMBL96753 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Cmax Audit: `CHEMBL96753` (Target: `hsd11b1`)

**Verdict:** `PK_SAFETY_BLOCK`

#### 1. Human Clinical & Pharmacokinetic Evidence
- **ChEMBL Clinical Status**: `CHEMBL96753` (`max_phase = None`, `pref_name = None`, `oral = False`, `first_approval = None`, PubChem CID `44326561`).
- **ClinicalTrials.gov v2**: `0` studies found for `CHEMBL96753`.
- **OpenFDA Drug Labels**: `0` labels found for `CHEMBL96753`.
- **EuropePMC Search**: `0` direct `CHEMBL96753` PK publications; `0` human `Cmax`, `fu` (fraction unbound), `%F` (oral bioavailability), or plasma `t1/2` parameters reported.

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `348.88` Da | **ALogP**: `4.976` | **TPSA**: `24.06` A^2 | **HBD**: `2` | **HBA**: `2` | **RotB**: `2`
- **Lipinski Ro5 Violations**: `0` | **QED**: `0.6824`
- **PAINS**: `none` | **Brenk**: `none`

#### 3. Safety Block Rationale & Verified ChEMBL Bioactivities
- **Structural & Reactivity Alerts (RDKit)**: PAINS = none; Brenk = none (high lipophilicity `ALogP = 4.976`, low `TPSA = 24.06`).
- **Off-Target Pharmacology (ChEMBL)**: Potent picomolar binding at `Rattus norvegicus` `5-hydroxytryptamine receptor 2B` (`5-HT2B`, `CHEMBL617615`: `-Log KB = 9.16`, ~0.69 nM, doc `CHEMBL1129044`, `PMID: 8709108`, J Med Chem 1996), posing severe cardiac valvulopathy and pulmonary hypertension risk. Zero `hsd11b1` bioactivity recorded.
