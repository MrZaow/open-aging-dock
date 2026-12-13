<!-- task_key=red_team_audit:rock2_NUTRA_441764 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — Silicristin (`rock2_NUTRA_441764`)
- **PK & Absorption Bottleneck**: Live ChEMBL profiling across `8` `>=70%` flavonolignan analogs (`SILICRISTIN A/B`, `ISOSILYCHRISTIN`) shows benign tox (`bbw=0`, `0 hERG`), **but prohibitive oral PK** (`oral: False`, **`TPSA = 166.14 A^2`**, `QED = 0.325`, `1` Ro5 violation) and heavy intestinal/hepatic Phase-II glucuronidation yielding nanomolar or lower free aglycone `Cmax,u` in humans.
- **Transporter Off-Target**: Inhibits hepatic uptake transporters **`OATP2B1` (`IC50 = 3.6 uM`) and `OATP1B1` (`IC50 = 9.0 uM`)** (`CHEMBL3526004`), creating statin/drug interaction risk with `0` `ROCK2` inhibition data.
- **Verdict (`DOWNGRADE_RISK`)**: Unbound plasma concentrations cannot realistically engage intracellular `ROCK2` (`-9.886 kcal/mol`) via standard oral nutraceutical dosing.