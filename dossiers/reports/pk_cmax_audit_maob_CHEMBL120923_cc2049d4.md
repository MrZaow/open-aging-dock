<!-- task_key=pk_cmax_audit:maob_CHEMBL120923 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Cmax Audit: `CHEMBL120923` (Target: `maob`)

**Verdict:** `PK_SAFETY_BLOCK`

#### 1. Human Clinical & Pharmacokinetic Evidence
- **ChEMBL Clinical Status**: `CHEMBL120923` (`max_phase = None`, `pref_name = None`, `oral = False`, `first_approval = None`, PubChem CID `11244952`).
- **ClinicalTrials.gov v2**: `0` studies found for `CHEMBL120923`.
- **OpenFDA Drug Labels**: `0` labels found for `CHEMBL120923`.
- **EuropePMC Search**: `0` direct `CHEMBL120923` PK publications; `0` human `Cmax`, `fu` (fraction unbound), `%F` (oral bioavailability), or plasma `t1/2` parameters reported.

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `347.41` Da | **ALogP**: `4.214` | **TPSA**: `46.61` A^2 | **HBD**: `0` | **HBA**: `4` | **RotB**: `2`
- **Lipinski Ro5 Violations**: `0` | **QED**: `0.6029`
- **PAINS**: `none` | **Brenk**: `phenol_ester`

#### 3. Safety Block Rationale & Verified ChEMBL Bioactivities
- **Structural & Reactivity Alerts (RDKit)**: Brenk alert `phenol_ester` (hydrolytically labile p-tolyl phenolic ester, compromising plasma stability); PAINS = none.
- **Off-Target Pharmacology (ChEMBL)**: Potent inhibition of `Homo sapiens` `3-oxo-5-alpha-steroid 4-dehydrogenase 1` (`CHEMBL828728`: `IC50 = 102.0 nM`, `pChEMBL = 6.99`; `CHEMBL810259`: `IC50 = 1050.0 nM`, `pChEMBL = 5.98`; `CHEMBL812007`: `IC50 = 1047.13 nM`, `pChEMBL = 5.98`) and `3-oxo-5-alpha-steroid 4-dehydrogenase 2` (`CHEMBL828727`: `IC50 = 553.0 nM`, `pChEMBL = 6.26`) across `CHEMBL1145142` (`PMID: 15582428`, 2005) and `CHEMBL1148350` (`PMID: 15214782`, 2004; measured `LogP = 4.05` in `CHEMBL858280`). Zero `maob` bioactivity recorded.
