<!-- task_key=red_team_audit:rock2_CHEMBL1742436 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `rock2_CHEMBL1742436` (`SEGANSERIN`)
- **MD, Ro5 & Cytotoxicity**: `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 2.155 A`, `100%` persistence, `-10.530 kcal/mol`, `MM-int = -38.86 kcal/mol`), **but** flags **`Ro5 = 1`** (**`ALogP = 5.42 > 5`**), low **`PSA = 37.61 A^2`**, poor **`QED = 0.3901`** (`MW = 471.55`, `CAS 87729-89-3`, `CID 71767`, `0` alerts), **`Vero C1008 CC50 = 10,200 nM`**, and `0` `ROCK2` data.
- **Live Analog hERG & 5-HT2 Confounder**: `2` `>=70%` analogs led by **`CHEMBL18331` (`PIRENPERONE`, `71.0%`)**, which carries live **`hERG` (`CHEMBL240`) `Potency = 4,466.8 nM` (`4.47 uM`)** alongside **`5-HT2` `Ki = 0.3–1.0 nM`** (`5-HT2C Ki = 60 nM`).
- **Verdict (`DOWNGRADE_RISK`)**: `Ro5 = 1` (`ALogP 5.42`), `10.2 uM` cytotoxicity, `4.47 uM` analog `hERG` flag, and sub-nanomolar `5-HT2` antagonism.