<!-- task_key=red_team_audit:nnmt_CHEMBL42415 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nnmt_CHEMBL42415`
- **Sub-Micromolar NMDA Liability**: Despite polar properties (`ALogP 1.62`, `PSA 96.18 A^2`, `0` close ChEMBL analogs), live ChEMBL records **`Glutamate receptor ionotropic NMDA 1 IC50 = 810.0 nM`** without `NNMT` MD validation (`mv = None`).
- **Verdict (`DOWNGRADE_RISK`)**: `810 nM` excitatory/CNS `NMDA-1` off-target.