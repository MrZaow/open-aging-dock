<!-- task_key=pk_cmax_audit:maob_CHEMBL95864 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Cmax Audit: `CHEMBL95864` (Target: `maob`)

**Verdict:** `PK_SAFETY_BLOCK`

#### 1. Human Clinical & Pharmacokinetic Evidence
- **ChEMBL Clinical Status**: `CHEMBL95864` (`max_phase = None`, `pref_name = None`, `oral = False`, `first_approval = None`, PubChem CID `275436`).
- **ClinicalTrials.gov v2**: `0` studies found for `CHEMBL95864`.
- **OpenFDA Drug Labels**: `0` labels found for `CHEMBL95864`.
- **EuropePMC Search**: `0` direct `CHEMBL95864` PK publications; `0` human `Cmax`, `fu` (fraction unbound), `%F` (oral bioavailability), or plasma `t1/2` parameters reported.

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `403.48` Da | **ALogP**: `2.316` | **TPSA**: `114.14` A^2 | **HBD**: `2` | **HBA**: `7` | **RotB**: `5`
- **Lipinski Ro5 Violations**: `0` | **QED**: `0.7438`
- **PAINS**: `none` | **Brenk**: `none`

#### 3. Safety Block Rationale & Verified ChEMBL Bioactivities
- **Structural & Reactivity Alerts (RDKit / SMILES)**: Contains a reactive covalent aryl sulfonyl fluoride (`-S(=O)(=O)F`) electrophilic warhead on a Baker's antifolate diamino-dihydrotriazine scaffold (RDKit PAINS = none, Brenk = none, reactive warhead verified directly in SMILES).
- **Off-Target Pharmacology (ChEMBL)**: Potent inhibition of `Mus musculus` `Dihydrofolate reductase` (`DHFR`) in L1210 leukemia tumor cells (`CHEMBL668842`: `Log 1/C = 8.1`, ~7.9 nM, doc `CHEMBL1125208`, `PMID: 1895302`, J Med Chem 1991), conferring cytotoxic antifolate risk. Zero `maob` bioactivity recorded.
