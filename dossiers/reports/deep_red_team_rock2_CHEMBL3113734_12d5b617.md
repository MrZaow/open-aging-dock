<!-- task_key=deep_red_team:rock2_CHEMBL3113734 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Deep Red-Team Audit — `UK-500001` (`rock2_CHEMBL3113734`)
- **Patent / Clinical Asset Status**: **Discontinued / shelved** **Pfizer** inhaled COPD `PDE4` candidate (`CAS 582332-31-8`, `CID 9876393`, `0` ChEMBL `>=70%` analogs, `0` `hERG`/`ROCK2` assays).
- **Severe Systemic PK & Primary Confounder**: Although `2.140 A` MD (`Ro5=0`, `QED 0.4535`), ChEMBL documents systemic-incompatible antedrug PK (**`Solubility < 1,000 nM`**, **`Fu = 0.0017` / `99.83%` PPB**, **`microsome CL = 116 mL/min/g`**, `rat CL = 97 mL/min/kg`) paired with sub-nanomolar **`PDE4A/B/D` inhibition (`IC50 = 0.38-0.631 nM`)** causing severe GI/emetogenic class liability.
- **Verdict (`DOWNGRADE_RISK`)**: Discontinued inhaled antedrug with `<1 uM` solubility, `0.17%` free fraction, rapid clearance, and `0.38 nM` `PDE4` confounding.