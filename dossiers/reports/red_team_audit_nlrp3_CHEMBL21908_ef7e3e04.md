<!-- task_key=red_team_audit:nlrp3_CHEMBL21908 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `CHEMBL21908` (`nlrp3_CHEMBL21908`)
- **Selectivity Warning vs Sibling**: Compared to `CHEMBL21841` (`1.213 A` MD, `1,100 nM` `5-LOX`), `CHEMBL21908` shows looser MD (`1.892 A`) and **2.5x stronger off-target `5-lipoxygenase` inhibition (`IC50 = 440 nM`)** across `4` `ZD-2138`-series analogs (`CHEMBL316091`/`21383` `79.3%`, `CHEMBL20448`/`277212` `78.0%`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Rank behind `CHEMBL21841` and require cell-free `NLRP3` ATPase/`SPR` selectivity (`>10x` over `440 nM` `ALOX5`) + aqueous solubility check (`4-methyl-THP` lipophilicity increase).