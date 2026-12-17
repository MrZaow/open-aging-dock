<!-- task_key=red_team_audit:nlrp3_CHEMBL13477 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL13477`
- **GPCR Clearance vs Borderline MD**: Clean `Ro5 = 0` (`ALogP 3.78`, `PSA 63.68 A^2`, `0` alerts), **`OXTR IC50 > 10 uM`**, **`AVPR IC50 > 100 uM`** (`4` analogs `74.2–86.9%`), **but** `3.040 A` `MARGINAL_BINDER` RMSD needs multi-seed MD confirmation.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Replicate `50 ns` MD + human `NLRP3` ATPase / `IL-1beta` testing.