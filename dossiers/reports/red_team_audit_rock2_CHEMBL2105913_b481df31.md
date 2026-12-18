<!-- task_key=red_team_audit:rock2_CHEMBL2105913 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `rock2_CHEMBL2105913` (`BARMASTINE`)
- **MD & Physicochemical Audit**: `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 1.983 A`, `100%` persistence, `-9.985 kcal/mol`, `MM-int = -40.25 kcal/mol`), **`Ro5 = 0`** (`MW = 483.58`, `ALogP = 3.51`, `PSA = 93.49 A^2`, `QED = 0.3786`, `CAS 99156-66-8`, `CID 71300`, `bbw=0`), **`0` ChEMBL alerts**, `0` `>=70%` analogs (`SARS-CoV-2 IC50 > 19.95 uM` only direct data).
- **Class Risk & Missing Data**: Investigational H1 antihistamine sharing the piperidinyl-aminobenzimidazole motif (astemizole class), with **`0` ChEMBL `hERG` (`CHEMBL240`)** or **`ROCK2` (`CHEMBL2973`)** measurements.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Mandatory `hERG` patch-clamp clearance, `ROCK2` `IC50`, `H1`/muscarinic selectivity check, and `3x100 ps` MD replication.