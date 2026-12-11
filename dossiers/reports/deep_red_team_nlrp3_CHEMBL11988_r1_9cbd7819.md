<!-- task_key=deep_red_team:nlrp3_CHEMBL11988:r1 | type=deep_red_team | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

## Round 1 Deep Red-Team Audit — `CHEMBL11988`
- **Patent / FTO**: Disclosed in a 2002 academic K_ATP study (`CHEMBL1135733`) — public domain composition-of-matter (**open FTO** for NLRP3 method-of-use and novel analogs; closest ChEMBL neighbors `CHEMBL268972` at `76.6%` and `CHEMBL12139` at `71.6%` have `0` nM records).
- **Verified RDKit & Alerts**: `MW = 457.55`, `MolLogP = 3.23`, `TPSA = 106.50 A^2`, `HBD = 2`, `HBA = 6`, `RotB = 4`, `QED = 0.733`, **`PAINS = 0`**.
- **Selectivity & Clinical Toxicity Flags**: Full-unit ChEMBL lookup revealed `ABCC9 (SUR2B) pKD = 5.25` (`Kd = 5.62 uM`). Because `CHEMBL11988` carries a **glibenclamide-like cyclohexyl-sulfonylurea** warhead, test **SUR1/Kir6.2 insulin-secretion (hypoglycemia)** and **MCC950-class DILI / hepatocyte GSH** counter-screens alongside NLRP3 ATPase IC50.
- **Verdict**: **`CONFIRMED`** — FTO-free sulfonylurea NLRP3 `STABLE_BINDER` with clear counter-screen plan.