<!-- task_key=red_team_audit:cd38_CHEMBL94579 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL94579`
- **Drift & Human Screen Margin**: Drifted to **`3.516 A` (`MARGINAL_BINDER`)**, borderline `ALogP = 4.89` / `QED = 0.6014`, `0` ChEMBL `>=70%` hits, with `Homo sapiens IC50 = 3,800 nM` (`37%` inhib) & `C3aR = 12,550 nM`.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Replicate `50 ns` MD stability, human `CD38 IC50`, & cytotoxicity screen.