<!-- task_key=red_team_audit:nlrp3_BROAD_00705 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `BINA` (`nlrp3_BROAD_00705`)
- **CNS Glutamate Off-Target & PK Failure**: Live ChEMBL (`CHEMBL593013` `100%`, `CID 86311024`) confirms **`mGluR2 EC50 = 27.54 nM` (`Emax = 213%`)** alongside **`ALogP = 6.79` (`Ro5 = 1`)**, poor systemic exposure (`rat Cmax = 97 nM`), `QED = 0.4452`, and zero MD stability validation.
- **Verdict (`DOWNGRADE_RISK`)**: Nanomolar `mGluR2` CNS potentiation and `ALogP 6.79` insolubility.