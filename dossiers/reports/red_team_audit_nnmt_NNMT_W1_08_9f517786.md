<!-- task_key=red_team_audit:nnmt_NNMT_W1_08 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `NNMT_W1_08` (`nnmt_NNMT_W1_08`)
- **Novelty & Fragment-LE Concern**: Live ChEMBL `>=70%` similarity yields **`0` hits** (`max_tanimoto = 0.212`, `QED = 0.816`, `0` PAINS/Brenk). Docks at `-9.644 kcal/mol` in `NNMT` (`9GVW`/`9GVM` + `SAH` contacting `ASP167_A`, `ASP197_A`, `SER201_A`, `TYR204_A`), nicely avoiding the `2-COOH` NMDA risk.
- **Unverified Kinetics**: **`md_verdict = None`**—a compact trisubstituted indole (~263 Da) lacks extended SAM/SAH-groove anchors and risks rapid off-rate (`k_off`) or weak `>1 uM` potency in aqueous cellular `1-MNA` assays.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Run OpenMM MD (`+SAH` vs apo) to confirm pocket residence, then measure `NNMT` MTase-Glo IC50 (`+/- SAH`) and `PNMT`/`COMT` methyltransferase selectivity.