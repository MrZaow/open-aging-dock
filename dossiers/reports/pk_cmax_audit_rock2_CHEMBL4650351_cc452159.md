<!-- task_key=pk_cmax_audit:rock2_CHEMBL4650351 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: PARPI (`[18F]-PARPi` Precursor) -> ROCK2 (`rock2_CHEMBL4650351`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Compound Identity, Route, and Microdose Regimen
- **Identity Clarification**: Although flagged `Phase 3` in the input queue (`max_phase=3.0` in ChEMBL) with the generic name `PARPI`, structure/InChIKey (`LTZZZXXIKHHTMO-UHFFFAOYSA-N`, PubChem `CID 130443213`, CAS `1919043-65-4`, `UNII-OWV057OPZ3`) and ChEMBL's sole drug indication link (`NCT03631017`, Head and Neck Neoplasms `max_phase_for_ind=1.0`) identify `CHEMBL4650351` as the cold/unlabeled precursor for the **positron emission tomography (PET) diagnostic tracer `[18F]-PARPi` (`PARPi-FL`)** (`MW 488.49`, `ALogP 3.39`, `PSA 86.37 Å²`, `HBD 1`, `0` Ro5 violations, `QED 0.48`).
- **Clinical Dosing (`NCT03631017`)**: Administered exclusively as a single **IV diagnostic microdose (`<100 µg`, `~10 mCi`)** for head and neck cancer PET/CT imaging (`60–120 min` post-injection), not as an oral therapeutic.
- **Human PK Gaps**: OpenFDA returned not found. Exact EuropePMC searches for `1919043-65-4` and `OWV057OPZ3` yielded `0` publications (broad `"PARPI"` queries hit generic PARP-inhibitor literature). Human oral `%F`, therapeutic `Cmax`, `fu`/protein binding, `t1/2`, and CSF concentrations do not exist.

## 2. ChEMBL Properties, Potency, and Safety
- **ChEMBL (`CHEMBL4650351`)**: `oral=false`, `parenteral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `first_approval=None`, **`0` bioactivity records**, `0` mechanism records, and `0` drug warnings.
- **Targets vs. ROCK2**: Zero experimental `ROCK2` bioactivity in ChEMBL (`-10.54 kcal/mol` docking only, `md_verdict: null`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: Only **`NCT03631017`** (`Phase 1/2`, `ACTIVE_NOT_RECRUITING`, `[18F]-PARPi` microdose PET imaging) maps to this molecule; the `80` CT.gov hits for `"PARPI"` reflect unrelated generic PARP-inhibitor trials (niraparib, talazoparib, olaparib).
- **Conclusion**: Diagnostic IV PET microdose (`<100 µg`) status, zero oral/therapeutic human PK (`%F`, `Cmax`, `fu`), and zero ROCK2 data dictate `PK_LOW_EXPOSURE`.