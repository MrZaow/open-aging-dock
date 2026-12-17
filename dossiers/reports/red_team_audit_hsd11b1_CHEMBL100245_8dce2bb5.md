<!-- task_key=red_team_audit:hsd11b1_CHEMBL100245 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `hsd11b1_CHEMBL100245`
- **Lipophilicity & Lack of Validation**: Violates `Ro5 = 1` (**`ALogP = 5.62`**, `PSA = 37.30 A^2`), lacks OpenMM MD stability (`mv = None`), and offers only `12%` unselective mouse data (`CHEMBL1651316` `100%`, `2313420` `80.5%`, `3109322` `76.1%`).
- **Verdict (`DOWNGRADE_RISK`)**: Severe `ALogP 5.62` insolubility without dynamic stabilization.