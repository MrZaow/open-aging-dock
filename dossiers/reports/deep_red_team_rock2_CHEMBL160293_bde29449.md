<!-- task_key=deep_red_team:rock2_CHEMBL160293 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Deep Red-Team Audit — `AMESERGIDE` (`rock2_CHEMBL160293`)
- **Analog Series & Off-Target Load**: Discontinued Eli Lilly Phase 2 ergoline (`LY-237733`, `PMID 15377745`, `9864262`). Live ChEMBL `>=70%` search yields **`14` active analogs** (`74.2–98.2%`, e.g., `CHEMBL346821 -Log KB = 10.33`) all driving sub-nanomolar **`5-HT2` antagonism (`-Log KB = 9.67`, `KB ~ 0.21 nM`)**.
- **PK & Validation Verdict (`DOWNGRADE_RISK`)**: While `5-HT2A/2B/2C` antagonism avoids valvulopathic `5-HT2B` agonism, **low `PSA = 37.27 A^2`** + `ALogP = 4.63` drives excessive CNS `5-HT2` occupancy, and ChEMBL contains zero `hERG` (`CHEMBL240`) or `ROCK2` (`CHEMBL2973`) potency data.