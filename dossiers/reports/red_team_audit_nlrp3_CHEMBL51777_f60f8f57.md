<!-- task_key=red_team_audit:nlrp3_CHEMBL51777 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL51777`
- **Ion-Channel & Opioid Screening Need**: Good `QED = 0.780` (`ALogP 4.34`, `TPSA 55.56 A^2`, `1.323 A` MD; duplicate `CHEMBL27790` `100%`, `CHEMBL52539` `83.3%` at `5.3 uM`), **however** blocks **`Brain Na+ channels` (`IC50 = 2,600 nM`, mouse in vivo `ED50 = 18.1 mg/kg`)**—classic `Nav`/cardiac `hERG` & opioid-scaffold pharmacology.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Test cell-free `NLRP3` ATPase `IC50` alongside `hERG`, `Nav1.5`, & `MOR/KOR/DOR`.