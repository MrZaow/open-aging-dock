<!-- task_key=red_team_audit:nlrp3_CHEMBL17198 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `nlrp3_CHEMBL17198`
- **Class Pharmacophore Risk**: Clean `ALogP = 3.19`, `QED = 0.711`, `TPSA = 73.16 A^2` at `2.831 A` MD, **but** live ChEMBL flags **`Unchecked IC50 = 20.0 nM`** within an ifenprodil-like piperidinol cluster (`CHEMBL1131319` + `3` analogs at `75.5–79.2%`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Mandatory **`GluN2B (NR2B)`**, **`hERG`**, and **`alpha1-adrenergic`** ion-channel counter-screen prior to progression.