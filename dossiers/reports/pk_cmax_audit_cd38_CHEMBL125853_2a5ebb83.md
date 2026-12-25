<!-- task_key=pk_cmax_audit:cd38_CHEMBL125853 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `cd38_CHEMBL125853` (`CHEMBL125853`, target `cd38`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase=None` (`pref_name=None`, `oral=False`, PubChem `CID 15599430`)
- **ClinicalTrials.gov v2**: `0` registered human clinical trials
- **OpenFDA Drug Labels**: `0` approved drug labels (only non-specific word collisions on generic synonyms)
- **Human PK Parameters**: `0` human PK, Cmax, fraction unbound (`fu`), or oral bioavailability (`%F`) records available.

### 2. RDKit Physicochemical & Structural Alert Profile
- MW=341.41 Da, ALogP=2.603, TPSA=71.0 A^2, HBD=1, HBA=4, RotB=2, Ro5 violations=0, QED=0.8987, PAINS=[none], Brenk=[none]

### 3. Verified ChEMBL / PubChem / EuropePMC Safety Evidence
- **Bioactivity & Cardiovascular Off-Target Risk**: ChEMBL (`CHEMBL1124957`, `PMID:2153210`, J Med Chem 1990; PubChem `CID 15599430`) reports inhibition of cardiac phosphodiesterase-3 (`CHEMBL2094125`, `CHEMBL764840`, `AID 159204`, `IC50 = 8000.0 nM`, `pChEMBL 5.10`) and in vivo canine hemodynamic changes after `1.875 mg/kg` i.v. dosing (`CHEMBL373`): `+36.0` (% myocardial contractile force, `CHEMBL668004`, `AID 57031`), `+7.0` (heart rate, `CHEMBL664315`, `AID 57020`), `-5.0` (mean arterial blood pressure, `CHEMBL667998`, `AID 57025`), with `ED50 > 1.875 mg.kg-1` (`CHEMBL668213`, `AID 59676`).
- **Safety Block Rationale**: Cardiac PDE3 inhibition and positive inotropy carry well-established arrhythmogenic and chronic cardiovascular mortality risks.
