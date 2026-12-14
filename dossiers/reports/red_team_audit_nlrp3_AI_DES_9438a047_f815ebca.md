<!-- task_key=red_team_audit:nlrp3_AI_DES_9438a047 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `ETP-DEAZA-01` (`nlrp3_AI_DES_9438a047`)
- **Design & MD Check**: `0` ChEMBL `>=70%` hits and newly confirmed OpenMM **`STABLE_BINDER` (`1.681 A` RMSD**, `-10.288 kcal/mol`), removing PIKK hinge nitrogens from `ETP-46464`. **Remaining hurdles**: bulky pentacyclic lipophilicity (`QED = 0.392`) risking low solubility/`CYP`, and zero experimental verification that `ATR`/`mTOR`/`DNA-PK` kinase potency is abolished.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Run cell-free `NLRP3` ATPase `IC50`, **`ATR`/`mTOR`** counter-screen (`>10 uM`), and `pH 7.4` kinetic solubility.