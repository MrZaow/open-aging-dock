<!-- task_key=red_team_audit:rock2_CHEMBL5095073 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `rock2_CHEMBL5095073` (`MOTUGIVATREP`)
- **MD & Structural Alert**: `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 2.116 A`, `100%` persistence, `-9.861 kcal/mol`, `MM-int = -36.13 kcal/mol`), **`Ro5 = 0`** (`MW = 403.40`, `ALogP = 4.36`, `PSA = 58.56 A^2`, **`QED = 0.7329`**, `bbw=0`), **but** ChEMBL flags **`Michael acceptor[Dundee]`** on its exocyclic chromanylidene-acetamide.
- **Missing Bioactivity & Class Margin**: `0` `>=70%` ChEMBL analogs, `0` direct ChEMBL activities, `0` `hERG` (`CHEMBL240`), `0` `ROCK2` (`CHEMBL2973`) records (ophthalmic `TRPV1` antagonist `SJP-0132`; systemic `TRPV1` blockade carries hyperthermia risk).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Needs `ROCK2` `IC50`, glutathione (`GSH`) reactivity check on the Michael-acceptor alert, `hERG`, systemic `TRPV1` margin, and `3x100 ps` MD.