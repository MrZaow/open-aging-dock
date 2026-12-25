<!-- task_key=pk_cmax_audit:hsd11b1_CHEMBL126453 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Cmax Audit: `CHEMBL126453` (Target: `hsd11b1`)

**Verdict:** `PK_SAFETY_BLOCK`

#### 1. Human Clinical & Pharmacokinetic Evidence
- **ChEMBL Clinical Status**: `CHEMBL126453` (`max_phase = None`, `pref_name = None`, `oral = False`, `first_approval = None`, PubChem CID `10361799`).
- **ClinicalTrials.gov v2**: `0` studies found for `CHEMBL126453`.
- **OpenFDA Drug Labels**: `0` labels found for `CHEMBL126453`.
- **EuropePMC Search**: `0` direct `CHEMBL126453` PK publications; `0` human `Cmax`, `fu` (fraction unbound), `%F` (oral bioavailability), or plasma `t1/2` parameters reported.

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `370.43` Da | **ALogP**: `3.344` | **TPSA**: `80.52` A^2 | **HBD**: `0` | **HBA**: `4` | **RotB**: `3`
- **Lipinski Ro5 Violations**: `0` | **QED**: `0.6129`
- **PAINS**: `none` | **Brenk**: `nitro_group, Oxygen-nitrogen_single_bond`

#### 3. Safety Block Rationale & Verified ChEMBL Bioactivities
- **Structural & Reactivity Alerts (RDKit)**: Brenk alerts `nitro_group` and `Oxygen-nitrogen_single_bond` from the 4-nitrophenylsulfonyl moiety (classic aromatic nitro mutagenicity/hepatotoxicity liability); PAINS = none.
- **Off-Target Pharmacology (ChEMBL)**: Preclinical binding at `Rattus norvegicus` Oxytocin receptor (`CHEMBL760423`: `IC50 = 16000.0 nM`, `pChEMBL = 4.80`, doc `CHEMBL1125325`, `PMID: 1331449`, J Med Chem 1992). Zero `hsd11b1` bioactivity recorded.
