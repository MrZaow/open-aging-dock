<!-- task_key=red_team_audit:nlrp3_CHEMBL3309444 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL3309444`
- **Primary Sulfonamide & Cytotoxicity Checks**: `1.916 A` MD RMSD (`ALogP 4.36`, `QED 0.686`, `COX-2 14.58 uM`, `COX-1 19.02 uM`, `3` analogs `70.9–80.4%`), **however** records `NON-PROTEIN TARGET GI50 = 1,090 nM` / `IC50 = 1,150 nM` (`HeLa 49.8 uM`) and contains an unsubstituted **`Ar-SO2NH2`** carrying strong `Carbonic Anhydrase II/IX` binding risk.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Test cell-free `NLRP3` ATPase `IC50`, **`CA-II`**, & `THP-1` viability (`CellTiter-Glo`).