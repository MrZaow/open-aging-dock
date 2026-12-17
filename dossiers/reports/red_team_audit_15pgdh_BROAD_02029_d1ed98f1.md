<!-- task_key=red_team_audit:15pgdh_BROAD_02029 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `GSK2578215A` (`15pgdh_BROAD_02029`)
- **Kinase Probe & PK Limitation**: Live ChEMBL (`CHEMBL2204495` `100%`, `CID 68107965`, `CAS 1285515-21-0`) flags `ALogP = 5.11` (`Ro5 = 1`), low `mouse F = 12.2%`, `QED = 0.4576`, high aromatic count (`MW 399`), & canonical nanomolar **`LRRK2` kinase inhibition** (`lung/kidney vacuolation risk`), lacking any `15-PGDH` MD run.
- **Verdict (`DOWNGRADE_RISK`)**: Potent `LRRK2` kinase off-target, poor `12.2%` oral `F`, & `ALogP > 5`.