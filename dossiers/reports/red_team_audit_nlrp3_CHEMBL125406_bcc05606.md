<!-- task_key=red_team_audit:nlrp3_CHEMBL125406 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL125406`
- **Solubility & Polar Contact Gap**: Tertiary sulfonamide avoids `CA-II` risk (`1.378 A` MD, `OTR IC50 = 3,000 nM`, `3` analogs `70.2–72.7%`), **however** combines elevated **`ALogP = 4.59` / low `TPSA = 37.38 A^2`** with only `1` polar contact out of `14` in the NACHT pocket.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Run kinetic solubility `pH 7.4`, cell-free `NLRP3` ATPase/`SPR` (`+/-` detergent), & `hERG`.