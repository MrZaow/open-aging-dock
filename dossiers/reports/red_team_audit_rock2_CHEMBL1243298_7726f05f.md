<!-- task_key=red_team_audit:rock2_CHEMBL1243298 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `rock2_CHEMBL1243298` (`QUILOSTIGMINE`)
- **MD & Physicochemical Profile**: `STABLE_BINDER` (`1.389 A`, `-10.229 kcal/mol`, `MM-int = -53.11 kcal/mol`, `QED = 0.7606`), `Ro5 = 0` (`MW = 377.49`, `ALogP = 3.61`, low `PSA = 36.02 A^2`, `CID 132228`, `0` alerts, `0` ChEMBL `>=70%` analogs, `0` `hERG`/`ROCK2` assays).
- **Primary Confounder & DILI Liability**: ChEMBL confirms potent covalent/carbamate **`Acetylcholinesterase` (`CHEMBL220`) `IC50 = 148 nM`** (driving cholinergic GI/bradycardia toxicity in Alzheimer's trials) AND **`Bile salt export pump` (`BSEP`, `CHEMBL6020`) `IC50 < 10,000 nM`** cholestatic DILI risk.
- **Verdict (`DOWNGRADE_RISK`)**: Sub-150 nM irreversible AChE carbamoylation plus `<10 uM` `BSEP` inhibition preclude safe chronic `ROCK2` repurposing.