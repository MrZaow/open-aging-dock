<!-- task_key=red_team_audit:nlrp3_BROAD_02129 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `HTH-01-015` (`nlrp3_BROAD_02129`)
- **Kinase Probe Off-Target & Missing MD**: `CHEMBL4303250` (`100%`, `CID 78357766`, `CAS 1613724-42-7`) has acceptable `Ro5 = 0` (`ALogP 4.16`, `PSA 91.21 A^2`, `MW 468.6`), **however** is a potent **`NUAK1` (`ARK5`) kinase inhibitor** with `QED = 0.4665` and `md_verdict = None` on `NLRP3`.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Run `50 ns` OpenMM MD, **`NUAK1`** counter-screen (`>10x` margin needed), & `NLRP3` ATPase `IC50`.