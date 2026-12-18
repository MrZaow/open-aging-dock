<!-- task_key=red_team_audit:rock2_CHEMBL2104819 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `rock2_CHEMBL2104819` (`LETRAZURIL`)
- **MD Drift vs Clean Physicochemical Profile**: Drifted in `1x50 ps` MD (**`MARGINAL_BINDER`, `mean RMSD = 4.256 A`**, `-10.003 kcal/mol`, weak `MM-int = -18.31 kcal/mol`), while keeping **`Ro5 = 0`** (`MW = 391.19`, `ALogP = 3.02`, `PSA = 91.54 A^2`, **`QED = 0.7432`**, `CID 59745`, `bbw=0`), **`0` ChEMBL alerts**, `0` `hERG`/`ROCK2` assays (`SARS-CoV-2 IC50 > 19.95 uM`).
- **Analogs >=70%**: `3` close analogs (`CHEMBL284733` `DICLAZURIL` `83.3%`, `315451` `83.3%`, `83521` `83.3%`) with antiparasitic *Eimeria* activity (`0.008 ug/mL`) and no human off-target liabilities in ChEMBL.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Needs `3x100 ps` replicate MD to resolve `4.256 A` drift alongside human `ROCK2` `IC50` and `hERG` (`CHEMBL240`).