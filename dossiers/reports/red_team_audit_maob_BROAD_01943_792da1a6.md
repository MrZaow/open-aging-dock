<!-- task_key=red_team_audit:maob_BROAD_01943 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — Gemigliptin (`maob_BROAD_01943`)
- **Clinical Safety & PK Profile**: `CHEMBL3707235` (`max_phase 3.0`, chronic oral T2D drug in Asia, `bbw=0`, `0` PAINS/hERG, `QED 0.656`, `ALogP 2.37`). Live `>=70%` ChEMBL similarity returns `6` fluorinated pyrimidino-piperidine analogs (including `CHEMBL4239161`, `84.1%` Tanimoto, human **`T1/2 = 16.7 hr`**).
- **Translation Risks**: Primary **`DPP-4` inhibition (`CHEMBL284`)** alters incretin/GLP-1 tone, elevated **`TPSA = 92.42 A^2`** may restrict CNS brain-to-plasma `Kp,uu`, and `-11.364 kcal/mol` docking (`FAD600_A`, `CYS172_A`, `ILE199_A`) is unconfirmed by MD or biochemistry.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Needs `MAO-B` vs `MAO-A` IC50 assay, OpenMM MD run, and CNS unbound `Kp,uu` measurement.