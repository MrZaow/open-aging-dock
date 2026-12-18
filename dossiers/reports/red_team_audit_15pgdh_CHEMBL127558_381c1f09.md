<!-- task_key=red_team_audit:15pgdh_CHEMBL127558 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `15pgdh_CHEMBL127558`
- **Leukotriene GPCR Confounder**: Without `15-PGDH` MD stability (`mv = None`), live ChEMBL confirms **`Cysteinyl leukotriene receptor (CysLT) inhibition = 88.0%`** (`Cavia 26%`, `5-LOX < 50%`), confounding airway/inflammatory prostaglandin readouts.
- **Verdict (`DOWNGRADE_RISK`)**: High `CysLT` GPCR blockade (`88%`) lacking MD stabilization.