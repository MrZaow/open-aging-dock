<!-- task_key=pk_cmax_audit:hsd11b1_CHEMBL96483 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Cmax Audit: `CHEMBL96483` (Target: `hsd11b1`)

**Verdict:** `PK_SAFETY_BLOCK`

#### 1. Human Clinical & Pharmacokinetic Evidence
- **ChEMBL Clinical Status**: `CHEMBL96483` (`max_phase = None`, `pref_name = None`, `oral = False`, `first_approval = None`, PubChem CID `44326552`).
- **ClinicalTrials.gov v2**: `0` studies found for `CHEMBL96483`.
- **OpenFDA Drug Labels**: `0` labels found for `CHEMBL96483`.
- **EuropePMC Search**: `0` direct `CHEMBL96483` PK publications; `0` human `Cmax`, `fu` (fraction unbound), `%F` (oral bioavailability), or plasma `t1/2` parameters reported.

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `358.44` Da | **ALogP**: `4.02` | **TPSA**: `61.36` A^2 | **HBD**: `3` | **HBA**: `3` | **RotB**: `3`
- **Lipinski Ro5 Violations**: `0` | **QED**: `0.6617`
- **PAINS**: `none` | **Brenk**: `none`

#### 3. Safety Block Rationale & Verified ChEMBL Bioactivities
- **Structural & Reactivity Alerts (RDKit)**: PAINS = none; Brenk = none.
- **Off-Target Pharmacology (ChEMBL)**: Tetrahydro-beta-carboline scaffold tested at `Rattus norvegicus` `5-hydroxytryptamine receptor 2B` (`5-HT2B`, `CHEMBL617615`: `-Log KB < 7.5`, i.e., `KB > 31.6 nM`, doc `CHEMBL1129044`, `PMID: 8709108`, J Med Chem 1996). 5-HT2B receptor engagement carries established cardiac valvulopathy and pulmonary hypertension class liability. Zero `hsd11b1` bioactivity recorded.
