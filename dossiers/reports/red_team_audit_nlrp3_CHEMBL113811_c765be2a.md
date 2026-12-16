<!-- task_key=red_team_audit:nlrp3_CHEMBL113811 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL113811`
- **Safety & Metabolic Watchouts**: Attractive polarity (`QED 0.812`, `ALogP 2.05`, `TPSA 83.14 A^2`, `1.682 A` MD, `1` analog `CHEMBL420500` `71.9%`), **however** records **`KOR IC50 = 2,280 nM`** (`DOR`/`MOR` `10 uM`), shares the `ML298`/`VU` `hERG`-prone `1-phenyl-1,3,8-triazaspiro[4.5]decan-4-one` motif, and carries a **`1,3-benzodioxole`** (`CYP2D6` mechanism-based inactivation risk).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Test cell-free `NLRP3` ATPase `IC50` + `hERG` + `CYP2D6` TDI & `OPRK1`.