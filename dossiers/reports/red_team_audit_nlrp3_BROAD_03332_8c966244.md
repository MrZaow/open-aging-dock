<!-- task_key=red_team_audit:nlrp3_BROAD_03332 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

### Red-Team Clinical Audit: `nlrp3_BROAD_03332` (**pexmetinib**)
- **Clinical Failure & Physicochemical Burden**: Pexmetinib (`CID 24765037`, `CAS 945614-12-0`, `oral: False`, `MW 556.64`, `ALogP 6.07`, **`QED 0.22`**, `2` Ro5 violations) showed high inter-patient oral PK variability in Phase 1 MDS trials (`300 mg BID` poorly tolerated: fatigue, rash, transaminitis, diarrhea) and lacks quantified `Cmax,u`.
- **Kinase Off-Target Burden (`CHEMBL3991601`)**: In addition to primary p38/Tie2, binds **`ABL1 (Kd = 211 nM)`**, **`ABL2 (351 nM)`**, **`DDR1 (363 nM)`**, and **`CDK17 (402 nM)`**.
- **Red-Team Verdict (`DOWNGRADE_RISK`)**: `ALogP 6.07` / `QED 0.22` and dose-limiting clinical kinase toxicity outweigh `2.103 A` NLRP3 MD binding.