<!-- task_key=pk_cmax_audit:rock2_CHEMBL2178573 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Ilacirnon -> ROCK2 (`rock2_CHEMBL2178573`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Dosing, Development Status, and PK Gaps
- **Clinical Trials & Termination**: Discontinued/unapproved oral **CCR2 antagonist** (`CCX140-B`, `CCX-140`; OpenFDA `not_found_or_404`) evaluated across `5` Phase 2 trials (`4` PK/safety-filtered): `NCT01447147` (diabetic nephropathy, `N=332`, completed), `NCT01028963` (T2D, `N=159`, completed), `NCT01440257` (`N=20`, completed), `NCT03536754` (FSGS, `N=46`, `5, 10, 15 mg` PO BID x12 wk, completed with posted results), and `NCT03703908` (FSGS, `N=5`, **TERMINATED: "Program not advancing"**).
- **PK & BBB Parameters**: **Zero quantitative human `Cmax`, `AUC`, `%F`, `fu`/protein binding, `t1/2`, or CSF concentrations** were reported in retrieved EuropePMC abstracts or ClinicalTrials.gov results (`PMID:43111602` notes albuminuria reduction in DKD without glycemic change). High polar surface area (**`PSA 117.70 Å²`**, `MW 495.87`, `ALogP 4.37`, `HBD 2`) predicts poor BBB penetration.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL2178573`)**: `max_phase=2.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `0` Ro5 violations, `QED 0.40`.
- **Targets vs. ROCK2**: Potent **CCR2 (`CHEMBL4015`) antagonist (`IC50 = 5.0 nM`, `pChEMBL = 8.30`)** with weak `CYP3A4` activity (`IC50 = 20,000 nM`). Zero experimental `ROCK2` bioactivity across `6` ChEMBL records (docking `-10.449 kcal/mol`).
- **Clinical Safety (`NCT03536754`, `NCT03703908`)**: In `NCT03536754`, `0` SAEs and `0` deaths occurred across `5 mg` (`8/11` other AEs), `10 mg` (`10/12`), and `15 mg` (`8/11`) vs placebo (`7/11`); in `NCT03703908`, `0/5` SAEs (`4/5` other AEs).

## 3. Audit Conclusion
- Program termination (`NCT03703908`), high `PSA` (`117.70 Å²`), unverified ROCK2 potency, and complete absence of published human `Cmax`/`%F`/`fu` PK enforce `PK_LOW_EXPOSURE`.