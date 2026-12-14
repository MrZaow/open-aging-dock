<!-- task_key=deep_red_team:nlrp3_BROAD_03637 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Deep Red-Team Audit — `PYM50028` (`nlrp3_BROAD_03637`)
- **Identity & Novelty Check**: Live ChEMBL `>=70%` search returns **`6` exact `100%` structural duplicates** including **`CHEMBL1171146` (`SARSASAPOGENIN`)** and tigogenin isomers (`>200` publications; zero novelty despite failed Phytopharm cogane Ph2 annotation).
- **Physicochemical & Assay Liabilities**: High lipophilicity (**`ALogP 5.79`, `Ro5 = 1`, `TPSA 38.69 A^2`**) in an unfunctionalized steroidal spirostan sapogenin confers poor aqueous solubility, **colloidal/micellar aggregation artifact risk** in cell-free ATPase & macrophage `IL-1beta` screens, and erratic oral bioavailability (`SARS-CoV-2 20 uM` CPE `CHEMBL4651402`).
- **Verdict (`DOWNGRADE_RISK`)**: Non-novel steroidal sapogenin with colloidal aggregation and PK liabilities.