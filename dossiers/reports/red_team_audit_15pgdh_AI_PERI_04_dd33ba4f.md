<!-- task_key=red_team_audit:15pgdh_AI_PERI_04 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `AI_PERI_04` (`15pgdh_AI_PERI_04`)
- **Series Contamination**: Despite crisp MD stability (`1.487 A`), live ChEMBL `>=70%` search hits **`CHEMBL114823` (`81.4%` Tanimoto, `NMDA IC50 = 320 nM`)** because `AI_PERI_04` preserves both the basic tertiary piperidine nitrogen and the internal propargyl alkyne (`Brenk` alert).
- **Verdict (`DOWNGRADE_RISK`)**: Fully superseded by alkyne-free, non-basic `AI_PERI_07` and `PIP-AMIDE-ACID`.