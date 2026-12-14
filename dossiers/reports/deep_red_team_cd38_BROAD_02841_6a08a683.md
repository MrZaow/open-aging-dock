<!-- task_key=deep_red_team:cd38_BROAD_02841 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Deep Red-Team Audit — `ML298` (`cd38_BROAD_02841`)
- **ChEMBL >=70% Analog & Off-Target Audit**: Academic Vanderbilt probe (`CHEMBL1903728` / `CHEMBL1907089`, `CID 53393916`) with `3` tight analogs (`CHEMBL1882896`/`1907011` `86.4%`, `1878016` `85.0%`) driving potent **`Phospholipase D2 (PLD2) IC50 = 355 nM`** (`PLD1 = 20 uM`).
- **Toxicity Verdict (`DOWNGRADE_RISK`)**: Although `1.230 A` stable in `CD38` MD, documented **`>50%` off-target inhibition at `hERG`, mu-opioid (`MOR`), and kappa-opioid (`KOR`) at `10 uM`** plus **`CYP2D6 IC50 = 7.9 uM`** represent an unacceptable cardiotoxic/CNS liability profile vs clean `CD38_W3_02` / `CHEMBL59397`.