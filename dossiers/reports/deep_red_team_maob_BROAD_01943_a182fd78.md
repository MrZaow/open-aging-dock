<!-- task_key=deep_red_team:maob_BROAD_01943 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Deep Red-Team Audit — Gemigliptin (`maob_BROAD_01943`)
- **Patent / FTO**: LG Chem `Zemiglo` (approved Korea 2012, `CHEMBL3707235` / `CHEMBL5598215`, `CID 11953153`, `5` analogs `CHEMBL4239161` `84.1%` T1/2 16.7h, `3644795` `74.2%`), late-2020s CoM expiry.
- **Selectivity & CNS PK Verdict (`DOWNGRADE_RISK`)**: Potent **`DPP-4 IC50 = 10.3 nM`** saturates incretin/GLP-1 pharmacology far below unverified MAO-B binding (`0` `MAOB` data), elevated **`TPSA = 92.42 A^2`** constrains CNS `Kp,uu`, and **`md_verdict = None`**—requires OpenMM MD + `MAO-B`/`MAO-A` biochemical IC50 first.