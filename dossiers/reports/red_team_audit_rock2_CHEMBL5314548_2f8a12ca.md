<!-- task_key=red_team_audit:rock2_CHEMBL5314548 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `rock2_CHEMBL5314548` (`USNOFLAST`)
- `QED 0.8097`, `Ro5=0`, `PSA 78.51 A^2`, `ALogP 3.11`, `STABLE_BINDER 1.933 A` (`1x50 ps`), `bbw=0`, `wd=False`.
- **Gap**: Primary `NLRP3` potency is `IC50 = 8.8 nM` (active Phase 2 asset, `PMID 40912514`, `40511876`), without measured `ROCK2 IC50` or ChEMBL `hERG`.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Requires recombinant `ROCK2` `IC50` vs `NLRP3` selectivity and `hERG` patch-clamp.