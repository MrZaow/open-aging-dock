<!-- task_key=red_team_audit:15pgdh_CHEMBL17533 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `CHEMBL17533` (`15pgdh_CHEMBL17533`)
- **Red-Team Comparison**: Relative to `-OCH2-` matched pair `CHEMBL17809`, `CHEMBL17533` reintroduces **`CysLT1` off-target activity (`85.0%` inhibition, `97%` guinea-pig)**, looser MD RMSD (`2.990 A` vs `2.593 A`), lower `QED` (`0.628` vs `0.722`), and an oxidizable **benzylic thioether** (`CYP` S-oxidation liability).
- **Verdict (`DOWNGRADE_RISK`)**: Deprioritize behind `CHEMBL17809`.