<!-- task_key=red_team_audit:cd38_CHEMBL60726 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL60726`
- **Mutagenicity Replacement Verdict (`DOWNGRADE_RISK`)**: Carries a classical **aromatic nitro (`-NO2`)** Ames mutagenicity/hepatotoxicity alert (`Dundee:nitro` / `MLSMR:Dye 16`, `4` analogs `71.4–79.6%`, `V1a 3.1 uM`). Both `CHEMBL59397` (`para-CONH2`) and `CHEMBL60502` (`para-F`) achieve higher `QED` (`0.89`/`0.83` vs `0.606`) without nitro toxicity—drop `CHEMBL60726`.