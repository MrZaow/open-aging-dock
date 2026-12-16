<!-- task_key=red_team_audit:nlrp3_CHEMBL11940 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL11940`
- **Reactive Liability**: Combines an internal aryl-alkyne (`Dundee:triple bond`, CYP mechanism-based inactivation risk) with an electrophilic quaternary C5-(arylsulfonyl)-thiazolidinedione (`Dundee:thioester` ring-opening/GSH reactivity across `3` analogs `CHEMBL11742`/`274371` `82.4%`, `11995` `80.8%`), lacking any nM enzyme/toxicity measurements.
- **Verdict (`DOWNGRADE_RISK`)**: Dual alkyne + thioester TZD reactive alerts.