<!-- task_key=red_team_audit:rock2_CHEMBL6068031 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `rock2_CHEMBL6068031` (`RISELCAFTOR`)
- **MD, Ro5 & Structural Alerts**: `STABLE_BINDER` (`1.762 A`, `-10.117 kcal/mol`, `MM-int = -40.15 kcal/mol`), **`Ro5 = 1`** (**`MW = 516.62 > 500`**, `ALogP = 4.76`, `PSA = 94.59 A^2`, low **`QED = 0.3970`**, `CAS 2799652-36-9`, `CID 164571563`). ChEMBL flags **`Dye 22[MLSMR]`** and **`Hetero_hetero[MLSMR]`** on the acylsulfonamide-quinoline.
- **Analogs >=70% & Primary Confounder**: `1` ChEMBL analog (`CHEMBL6151253` `100%`, `CFTR EC50 = 30 nM`), `0` `hERG`/`ROCK2` assays. Live ChEMBL confirms **`CFTR` (`CHEMBL4051`) `EC50 = 10 nM`** for cystic fibrosis.
- **Verdict (`DOWNGRADE_RISK`)**: `Ro5 = 1` (`MW 516.6`), low `QED 0.397`, two MLSMR structural alerts, and `10 nM` `CFTR` primary potency confounder.