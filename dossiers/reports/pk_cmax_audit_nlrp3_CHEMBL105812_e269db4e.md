<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL105812 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Cmax Audit: `CHEMBL105812` (Target: `nlrp3`)

**Verdict:** `PK_SAFETY_BLOCK`

#### 1. Human Clinical & Pharmacokinetic Evidence
- **ChEMBL Clinical Status**: `CHEMBL105812` (`max_phase = None`, `pref_name = None`, `oral = False`, `first_approval = None`, PubChem CID `44337641`).
- **ClinicalTrials.gov v2**: `0` studies found for `CHEMBL105812`.
- **OpenFDA Drug Labels**: `0` labels found for `CHEMBL105812`.
- **EuropePMC Search**: `0` direct `CHEMBL105812` PK publications; `0` human `Cmax`, `fu` (fraction unbound), `%F` (oral bioavailability), or plasma `t1/2` parameters reported.

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `444.58` Da | **ALogP**: `2.709` | **TPSA**: `67.5` A^2 | **HBD**: `2` | **HBA**: `5` | **RotB**: `5`
- **Lipinski Ro5 Violations**: `0` | **QED**: `0.6335`
- **PAINS**: `none` | **Brenk**: `none`

#### 3. Safety Block Rationale & Verified ChEMBL Bioactivities
- **Structural & Reactivity Alerts (RDKit)**: PAINS = none; Brenk = none.
- **Off-Target Pharmacology (ChEMBL)**: Potent `Rattus norvegicus` `Serotonin 3 (5-HT3) receptor` binding (`CHEMBL872920`: `Ki = 23.1 nM`, `pChEMBL = 7.64`) and weak `5-hydroxytryptamine receptor 1A` binding (`CHEMBL616066`: `Ki > 1000.0 nM`), doc `CHEMBL1136226`, `PMID: 12951088` (Bioorg Med Chem Lett 2003). Sub-30 nM serotonergic 5-HT3 off-target engagement precludes chronic repurposing. Zero `nlrp3` bioactivity recorded.
