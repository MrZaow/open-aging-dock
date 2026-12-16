<!-- task_key=red_team_audit:nlrp3_CHEMBL31691 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL31691`
- **Matched-Pair Deficit**: Swapping `7-azaindole` (`CHEMBL31645`) for `benzofuran` raises `ALogP` (`4.19` vs `3.32`), weakens `QED` (`0.673`), and worsens **`OXTR` off-target binding 2x (`Ki = 398.11 nM`**, `CHEMBL286084` `85.7%`, `282577` `70.5%`), with `1.450 A` MD RMSD.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Prioritize `CHEMBL31645` first; counter-screen `OXTR`/`AVPR` alongside `NLRP3` ATPase `IC50`.