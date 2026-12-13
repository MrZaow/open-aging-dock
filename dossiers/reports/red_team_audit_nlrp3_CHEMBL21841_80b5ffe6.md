<!-- task_key=red_team_audit:nlrp3_CHEMBL21841 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `CHEMBL21841` (`nlrp3_CHEMBL21841`)
- **Confounder & Clinical Series Audit**: Live ChEMBL links `CHEMBL21841` (`ALOX5 IC50 = 1,100 nM`, `80.0%` Tanimoto to clinical non-redox 5-LOX inhibitor **`ZD-2138` / `CHEMBL20403`**). Because leukotriene B4 (`LTB4`/`ALOX5`) amplifies cellular inflammasome priming, cell-based `IL-1beta` readouts could reflect indirect `5-LOX` suppression rather than direct `NLRP3` (`1.213 A` MD `STABLE_BINDER`) binding.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Mandate cell-free `NLRP3` NACHT ATPase / `SPR` (to decouple from `5-LOX`) plus `hERG` & microsome stability checks.