<!-- task_key=red_team_audit:nnmt_CHEMBL42867 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nnmt_CHEMBL42867`
- **Sub-400 nM Melatonin Off-Target**: Without MD verification (`mv = None`), live ChEMBL reports **`Melatonin receptor Ki = 377.0 nM`** alongside `517.4 nM` phenotypic potency (`Shiga toxin 3.18 uM`; `3` analogs `72.3–80.5%`).
- **Verdict (`DOWNGRADE_RISK`)**: Circadian `MT1/MT2` GPCR off-target (`377 nM`) at modest docking (`-8.55 kcal/mol`).