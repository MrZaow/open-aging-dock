<!-- task_key=red_team_audit:nnmt_CHEMBL58164 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `CHEMBL58164` (`nnmt_CHEMBL58164`)
- **Off-Target Liability**: Live ChEMBL documents **`Glutamate NMDA receptor IC50 = 6,960 nM` (`6.96 uM`)**, expected for a `5-chloro-2-oxo-tetrahydroquinoline-3-carboxylate` kynurenate mimic, paired with **`md_verdict = None`** and modest `-8.671 kcal/mol` fragment affinity (`0` other ChEMBL `>=70%` neighbors).
- **Verdict (`DOWNGRADE_RISK`)**: Unfavorable fragment selectivity margin vs `6.96 uM` `NMDA`; prefer `NNMT_W1_08` (`2-CF3-amide`) or `CHEMBL36962`.