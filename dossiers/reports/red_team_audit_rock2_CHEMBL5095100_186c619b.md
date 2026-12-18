<!-- task_key=red_team_audit:rock2_CHEMBL5095100 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `rock2_CHEMBL5095100` (`FULIMETIBANT`)
- **MD & Lipophilicity Failure**: `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 1.502 A`, `100%` persistence, `-10.159 kcal/mol`, `MM-int = -33.82 kcal/mol`), **but** ChEMBL (`CHEMBL5095100`, `CAS 2231142-90-6`, `CID 135150671`, `oral=False`, `bbw=0`) flags **`Ro5 = 1`** (**`ALogP = 5.80 > 5`**, `MW = 487.45`, `PSA = 84.22 A^2`, low **`QED = 0.4306`**).
- **ChEMBL Coverage**: `0` structural alerts, `0` `>=70%` ChEMBL analogs, `0` direct bioactivity assays, `0` `hERG` (`CHEMBL240`), and `0` `ROCK2` (`CHEMBL2973`) measurements.
- **Verdict (`DOWNGRADE_RISK`)**: Severe `ALogP 5.80` (`Ro5 = 1`) insolubility/PPB risk, low `QED 0.431`, and complete lack of `ROCK2`/`hERG` data.